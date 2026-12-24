from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .audit import RoutingOrderError, audit_rules, resolve_conflicts
from .curation import curate_rules
from .fetch import FetchError, fetch_source
from .manifest import ManifestError, load_manifest
from .preflight import TARGETS, render_target
from .release_guard import check_release
from .preview import build_priority_preview, render_priority_preview_markdown
from .render import (
    render_audit,
    render_category_filters,
    render_conflicts,
    render_filter_remote_conf,
    render_json,
    render_mihomo_category_filters,
    render_mihomo_priority_providers,
    render_mihomo_rule_providers,
    render_mihomo_rules,
    render_quantumultx_priority_overrides,
    sync_mihomo_profile,
    sync_quantumultx_profile,
)


def _default_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _manifest_arg(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--manifest", default="sources/quantumultx.yaml")


def _prepare_staging_output(output_dir: Path) -> Path:
    """Create a same-filesystem staging copy without touching the live output."""

    resolved_output = output_dir.resolve()
    if resolved_output == resolved_output.parent or resolved_output == Path.cwd().resolve():
        raise OSError(f"refusing unsafe output directory: {output_dir}")
    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(
        tempfile.mkdtemp(
            prefix=f".ruleforge-staging-{resolved_output.name}-",
            dir=resolved_output.parent,
        )
    )
    try:
        if resolved_output.exists():
            if not resolved_output.is_dir():
                raise OSError(f"output path is not a directory: {output_dir}")
            shutil.copytree(resolved_output, staging, dirs_exist_ok=True)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return staging


def _publish_staging_output(staging: Path, output_dir: Path) -> None:
    """Replace the live output only after the staged build is complete."""

    resolved_output = output_dir.resolve()
    backup = resolved_output.parent / (
        f".ruleforge-backup-{resolved_output.name}-{uuid.uuid4().hex}"
    )
    moved_existing = False
    try:
        if resolved_output.exists():
            resolved_output.replace(backup)
            moved_existing = True
        staging.replace(resolved_output)
    except BaseException:
        if moved_existing and not resolved_output.exists() and backup.exists():
            backup.replace(resolved_output)
        raise
    if backup.exists():
        try:
            shutil.rmtree(backup)
        except OSError as exc:
            print(f"warning: unable to remove output backup {backup}: {exc}", file=sys.stderr)


def _lint(args: argparse.Namespace) -> int:
    _, sources = load_manifest(args.manifest)
    enabled = [source for source in sources if source.enabled]
    formats: dict[str, int] = {}
    for source in enabled:
        formats[source.format] = formats.get(source.format, 0) + 1
    print(f"manifest={args.manifest}")
    print(f"sources={len(sources)} enabled={len(enabled)} formats={formats}")
    return 0


def _build(args: argparse.Namespace) -> int:
    manifest_data, sources = load_manifest(args.manifest)
    target = str(manifest_data["target"]).lower()
    if target not in {"quantumult-x", "mihomo"}:
        raise ManifestError(f"unsupported target: {target}")
    output_dir = Path(args.output_dir or f"outputs/{target}")
    cache_dir = Path(args.cache_dir)
    diagnostics_dir = Path(args.diagnostics_dir) if args.diagnostics_dir else None
    if diagnostics_dir is not None:
        diagnostic_path, output_path = diagnostics_dir.resolve(), output_dir.resolve()
        if (diagnostic_path == output_path or diagnostic_path in output_path.parents
                or output_path in diagnostic_path.parents):
            raise ManifestError("diagnostics directory must not overlap the output directory")
    all_rules = []
    parse_issues = []
    fetch_errors = []
    unsupported = []
    source_metadata = []
    metadata_cache: dict[str, bytes] = {}
    for source in sources:
        if not source.enabled:
            continue
        try:
            resource = fetch_source(
                source,
                cache_dir,
                target=target,
                timeout=args.timeout,
                offline=args.offline,
                refresh=args.refresh,
                metadata_cache=metadata_cache,
            )
        except FetchError as exc:
            fetch_errors.append(str(exc))
            continue
        result = resource.parsed
        if target == "mihomo":
            unsupported.extend(resource.unsupported_mihomo_rules)
        all_rules.extend(result.rules)
        parse_issues.extend(issue.to_dict() for issue in result.issues)
        if not result.rules:
            parse_issues.append(
                {
                    "source_id": source.id,
                    "line_number": 0,
                    "message": "source produced no rules",
                    "raw": "",
                }
            )
        source_metadata.append(
            {
                "id": source.id,
                "url": source.url,
                "resolved_url": resource.resolved_url or source.url,
                "sha256": resource.sha256,
                "from_cache": resource.from_cache,
                "rule_count": len(result.rules),
                "issue_count": len(result.issues),
            }
        )

    if fetch_errors or parse_issues:
        if diagnostics_dir is not None:
            render_json({
                "generated_at_utc": datetime.now(timezone.utc).isoformat(),
                "target": target,
                "fetch_errors": fetch_errors,
                "parse_issues": parse_issues,
                "sources": source_metadata,
            }, diagnostics_dir / "build-failure.json")
        print(
            f"error: fetch_errors={len(fetch_errors)} parse_issues={len(parse_issues)}; "
            "existing outputs were left unchanged",
            file=sys.stderr,
        )
        for message in fetch_errors[:5]:
            print(f"error: {message}", file=sys.stderr)
        for issue in parse_issues[:5]:
            print(
                f"error: {issue['source_id']}:{issue['line_number']}: {issue['message']}",
                file=sys.stderr,
            )
        return 1

    if unsupported:
        sample = ", ".join(
            f"{rule.source_id}:{rule.line_number}:{rule.rule_type}" for rule in unsupported[:10]
        )
        print(f"error: unsupported Mihomo rules={len(unsupported)} sample={sample}", file=sys.stderr)
        return 3

    candidate_audit = audit_rules(all_rules, target=target)
    curation = curate_rules(all_rules)
    audit = audit_rules(curation.rules, target=target)
    resolution = resolve_conflicts(audit)
    priority_override_rules = resolution.priority_override_rules
    priority_preview = build_priority_preview(resolution, target=target)
    generated_at_utc = datetime.now(timezone.utc).isoformat()
    category_policies: dict[str, str] = {}
    for source in sources:
        if not source.enabled:
            continue
        previous_policy = category_policies.get(source.category)
        if previous_policy is not None and previous_policy != source.policy:
            raise ManifestError(
                f"category {source.category} has mixed policies: "
                f"{previous_policy!r} and {source.policy!r}"
            )
        category_policies[source.category] = source.policy
    if diagnostics_dir is not None:
        unresolved = resolution.unresolved_decisions
        counts = Counter(
            (item.conflict.kind, *sorted((item.conflict.left.category, item.conflict.right.category)))
            for item in unresolved
        )
        render_json({
            "generated_at_utc": generated_at_utc,
            "target": target,
            "sources": source_metadata,
            "summary": resolution.to_summary_dict(),
            "unresolved_groups": [
                {"kind": key[0], "categories": list(key[1:]), "count": count}
                for key, count in counts.most_common()
            ],
            "unresolved": [
                {"conflict": item.conflict.to_dict(), "reason": item.reason}
                for item in unresolved
            ],
        }, diagnostics_dir / "conflicts.json")
        for key, count in counts.most_common(10):
            print(f"unresolved group: {key[0]} {key[1]} / {key[2]} = {count}")
        for item in unresolved[:10]:
            conflict = item.conflict
            print(f"unresolved sample: {conflict.left.rule_type},{conflict.left.value} "
                  f"{conflict.left.source_id}:{conflict.left.policy} / "
                  f"{conflict.right.source_id}:{conflict.right.policy}")
    if args.fail_on_conflict and resolution.unresolved_decisions:
        print(
            f"error: unresolved conflicts={len(resolution.unresolved_decisions)}; "
            "existing outputs were left unchanged",
            file=sys.stderr,
        )
        return 2

    staging_output = _prepare_staging_output(output_dir)
    try:
        category_renderer = (
            render_mihomo_category_filters if target == "mihomo" else render_category_filters
        )
        relative_root = f"outputs/{target}/categories"
        candidate_categories = category_renderer(
            candidate_audit.kept_rules,
            staging_output / "categories" / "candidates",
            generated_at_utc=generated_at_utc,
            relative_prefix=f"{relative_root}/candidates",
            category_policies=category_policies,
        )
        safe_categories = category_renderer(
            resolution.rules,
            staging_output / "categories" / "safe",
            generated_at_utc=generated_at_utc,
            relative_prefix=f"{relative_root}/safe",
            category_policies=category_policies,
        )
        priority_providers: list[dict[str, object]] = []
        if target == "mihomo":
            priority_providers, inline_priority_rules = render_mihomo_priority_providers(
                priority_override_rules,
                staging_output / "priority",
                constraints=resolution.constraints,
                generated_at_utc=generated_at_utc,
                relative_prefix=f"outputs/{target}/priority",
            )
            render_mihomo_rule_providers(
                safe_categories,
                staging_output / "rule-providers.safe.yaml",
                repository_base_url=args.repository_base_url,
                priority_entries=priority_providers,
            )
            render_mihomo_rules(
                safe_categories,
                staging_output / "rules.safe.yaml",
                priority_rules=inline_priority_rules,
                priority_entries=priority_providers,
            )
        else:
            priority_path = staging_output / "priority-overrides.safe.list"
            render_quantumultx_priority_overrides(
                priority_override_rules,
                priority_path,
                generated_at_utc=generated_at_utc,
            )
            render_filter_remote_conf(
                safe_categories,
                staging_output / "filter_remote.safe.conf",
                repository_base_url=args.repository_base_url,
                title="Resolved category filters (business priority)",
                priority_file="outputs/quantumult-x/priority-overrides.safe.list",
            )
        render_audit(
            audit,
            staging_output / "audit.json",
            resolution=resolution,
            shared_infrastructure_risks=candidate_audit.shared_infrastructure_risks,
        )
        render_conflicts(
            audit.conflicts,
            staging_output / "conflicts.md",
            resolution=resolution,
            shared_infrastructure_risks=candidate_audit.shared_infrastructure_risks,
        )
        render_json(priority_preview.to_dict(), staging_output / "priority-preview.json")
        render_priority_preview_markdown(
            priority_preview,
            staging_output / "priority-preview.md",
        )
        render_json(
            {
                "generated_at_utc": generated_at_utc,
                "generator_version": __version__,
                "manifest": manifest_data,
                "source_count": len(sources),
                "enabled_source_count": len([source for source in sources if source.enabled]),
                "parsed_rule_count": len(all_rules),
                "curated_rule_count": len(curation.rules),
                "curation_drop_count": len(curation.dropped),
                "curation_move_count": len(curation.moved),
                "candidate_kept_rule_count": len(candidate_audit.kept_rules),
                "kept_rule_count": len(audit.kept_rules),
                "safe_rule_count": len(resolution.rules),
                "resolved_rule_count": len(resolution.rules),
                "conflicted_rule_count": len(audit.conflicted_rules),
                "duplicate_count": len(audit.duplicates),
                "conflict_count": len(audit.conflicts),
                "resolved_conflict_count": len(resolution.preferred_decisions),
                "blackmatrix_preferred_conflict_count": len(resolution.blackmatrix_decisions),
                "source_preferred_conflict_count": len(resolution.source_decisions),
                "direct_preferred_conflict_count": len(resolution.direct_decisions),
                "specific_preferred_conflict_count": len(resolution.specific_decisions),
                "category_preferred_conflict_count": len(resolution.category_decisions),
                "value_category_preferred_conflict_count": len(
                    resolution.value_category_decisions
                ),
                "protective_reject_conflict_count": len(resolution.protective_reject_decisions),
                "fallback_conflict_count": len(resolution.fallback_decisions),
                "ordered_overlap_count": len(resolution.ordered_overlap_decisions),
                "routing_constraint_count": len(resolution.constraints),
                "priority_override_rule_count": len(priority_override_rules),
                "unresolved_conflict_count": len(resolution.unresolved_decisions),
                "shared_infrastructure_risk_count": len(
                    candidate_audit.shared_infrastructure_risks
                ),
                "resolution": resolution.to_summary_dict(),
                "priority_preview": priority_preview.summary_dict(),
                "candidate_categories": candidate_categories,
                "safe_categories": safe_categories,
                **({"priority_providers": priority_providers} if target == "mihomo" else {}),
                "parse_issue_count": len(parse_issues),
                "fetch_error_count": len(fetch_errors),
                "sources": source_metadata,
                "parse_issues": parse_issues,
                "fetch_errors": fetch_errors,
            },
            staging_output / "build.json",
        )
        render_json(curation.to_dict(), staging_output / "curation.json")
        _publish_staging_output(staging_output, output_dir)
    finally:
        if staging_output.exists():
            shutil.rmtree(staging_output, ignore_errors=True)
    print(
        f"sources={len(source_metadata)} parsed_rules={len(all_rules)} "
        f"curated_rules={len(curation.rules)} curation_drops={len(curation.dropped)} "
        f"curation_moves={len(curation.moved)} "
        f"kept_rules={len(audit.kept_rules)} resolved_rules={len(resolution.rules)}"
    )
    print(
        f"duplicates={len(audit.duplicates)} conflicts={len(audit.conflicts)} "
        f"source_preferred={len(resolution.source_decisions)} "
        f"direct_preferred={len(resolution.direct_decisions)} "
        f"specific_preferred={len(resolution.specific_decisions)} "
        f"category_preferred={len(resolution.category_decisions)} "
        f"value_category_preferred={len(resolution.value_category_decisions)} "
        f"protective_reject={len(resolution.protective_reject_decisions)} "
        f"fallback={len(resolution.fallback_decisions)} "
        f"ordered_overlap={len(resolution.ordered_overlap_decisions)} "
        f"unresolved={len(resolution.unresolved_decisions)} parse_issues={len(parse_issues)}"
    )
    print(
        f"priority_preview_candidates={len(priority_preview.candidate_rules)} "
        f"priority_preview_review={priority_preview.status_counts.get('review-required', 0)} "
        f"priority_preview_unwitnessed={priority_preview.status_counts.get('unwitnessed', 0)}"
    )
    print(f"output={output_dir}")
    return 0


def _preflight(args: argparse.Namespace) -> int:
    baseline = Path(args.baseline).resolve()
    if args.report:
        report_file = Path(args.report).resolve()
        protected = (baseline,) + ((Path(args.candidate).resolve(),) if args.candidate else ())
        if any(report_file == root or root in report_file.parents for root in protected):
            raise ManifestError("report must be outside the baseline and candidate outputs")

    sections = [
        "# RuleForge 更新预检",
        "比较已发布基线和候选结果；忽略生成时间、注释和空行。"
        "骤减指至少减少 10 条且降幅至少 30%；缺失或空文件单独标出。"
        "预检不发布，不修改现有输出。",
    ]
    failed = False
    with tempfile.TemporaryDirectory(prefix="ruleforge-preflight-") as temp:
        temp_dir = Path(temp)
        candidate = Path(args.candidate).resolve() if args.candidate else temp_dir / "outputs"
        for target in TARGETS:
            if not args.candidate:
                manifest = "quantumultx.yaml" if target == "quantumult-x" else "mihomo.yaml"
                command = [
                    sys.executable, str(_default_root() / "tools/ruleforge.py"), "build",
                    "--manifest", str(_default_root() / "sources" / manifest),
                    "--output-dir", str(candidate / target), "--cache-dir", str(temp_dir / "cache"),
                    "--timeout", str(args.timeout), "--refresh", "--fail-on-conflict",
                ]
                result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace",
                                        env={**os.environ, "PYTHONIOENCODING": "utf-8"})
                if result.returncode:
                    failed = True
                    stderr = result.stderr.strip() or "No build diagnostics."
                    print(f"{target}: {stderr}", file=sys.stderr)
                    sections.append(f"## {target}\n\n刷新或构建失败（退出码 {result.returncode}）；未生成可比较结果。详见终端错误输出。")
                    continue
            try:
                sections.append(render_target(baseline, candidate, target))
            except (ValueError, OSError) as exc:
                failed = True
                print(f"{target}: {exc}", file=sys.stderr)
                sections.append(f"## {target}\n\n无法比较：缺少有效的构建摘要或生成文件无法读取。详见终端错误输出。")
    report = "\n\n".join(sections) + "\n"
    if args.report:
        with report_file.open("x", encoding="utf-8") as file:
            file.write(report)
        print(f"report={report_file}")
    else:
        sys.stdout.write(report)
    return int(failed)


def _sync_profile(args: argparse.Namespace) -> int:
    profile_path = Path(args.profile)
    original = profile_path.read_bytes().decode("utf-8")
    rules_path = Path(args.rules)
    try:
        if args.synchronize is sync_mihomo_profile:
            providers_text = None
            providers_arg = getattr(args, "providers", None)
            if providers_arg is not None:
                providers_text = Path(providers_arg).read_text(encoding="utf-8")
            else:
                sibling = rules_path.with_name("rule-providers.safe.yaml")
                if sibling.is_file():
                    providers_text = sibling.read_text(encoding="utf-8")
            updated = args.synchronize(
                original,
                rules_path.read_text(encoding="utf-8"),
                providers=providers_text,
            )
        else:
            updated = args.synchronize(original, rules_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise ManifestError(str(exc)) from exc
    if args.check:
        if original != updated:
            print(f"error: profile routing differs from generated rules; run {args.command}", file=sys.stderr)
            return 1
        print("Profile routing matches generated rules")
        return 0
    output = Path(args.output) if args.output else profile_path
    output.write_bytes(updated.encode("utf-8"))
    print(f"profile={output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ruleforge")
    subparsers = parser.add_subparsers(dest="command", required=True)

    lint = subparsers.add_parser("lint", help="validate the source manifest")
    _manifest_arg(lint)
    lint.set_defaults(handler=_lint)

    build = subparsers.add_parser("build", help="fetch, parse, audit and render rules")
    _manifest_arg(build)
    build.add_argument("--output-dir")
    build.add_argument("--diagnostics-dir", help="independent audit directory; never publishes rules")
    build.add_argument("--cache-dir", default=".cache/ruleforge")
    build.add_argument("--timeout", type=float, default=30.0)
    build.add_argument("--offline", action="store_true")
    build.add_argument("--refresh", action="store_true")
    build.add_argument(
        "--repository-base-url",
        default="https://raw.githubusercontent.com/hope140/RuleForge/main",
        help="base URL used in filter_remote.safe.conf",
    )
    build.add_argument("--fail-on-conflict", action="store_true")
    build.set_defaults(handler=_build)

    preflight = subparsers.add_parser("preflight", help="compare refreshed rules against the published baseline without publishing")
    preflight.add_argument("--baseline", default="outputs", help="directory containing the baseline target outputs")
    preflight.add_argument("--candidate", help="compare already-built target outputs instead of refreshing")
    preflight.add_argument("--report", help="write a new UTF-8 Markdown file instead of printing")
    preflight.add_argument("--timeout", type=float, default=30.0, help="upstream request timeout in seconds")
    preflight.set_defaults(handler=_preflight)

    release = subparsers.add_parser("check-release", help="reject severe rule loss before publishing")
    release.add_argument("--baseline", required=True, type=Path, help="previously published outputs directory")
    release.add_argument("--candidate", default=Path("outputs"), type=Path, help="freshly built outputs directory")
    release.set_defaults(handler=lambda args: check_release(args.baseline, args.candidate))

    for command, profile, rules, synchronize in (
        ("sync-mihomo-profile", "profiles/mihomo/config.example.yaml",
         "outputs/mihomo/rules.safe.yaml", sync_mihomo_profile),
        ("sync-qx-profile", "profiles/quantumult-x/config.example.conf",
         "outputs/quantumult-x/filter_remote.safe.conf", sync_quantumultx_profile),
    ):
        sync = subparsers.add_parser(command, help="sync the example profile's managed routing section")
        sync.add_argument("--profile", default=profile)
        sync.add_argument("--rules", default=rules)
        if synchronize is sync_mihomo_profile:
            sync.add_argument("--providers", help="generated Mihomo rule-providers YAML")
        mode = sync.add_mutually_exclusive_group()
        mode.add_argument("--output", help="write an assembled profile to another file")
        mode.add_argument("--check", action="store_true", help="fail on drift without writing")
        sync.set_defaults(handler=_sync_profile, synchronize=synchronize)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.handler(args))
    except (ManifestError, RoutingOrderError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
