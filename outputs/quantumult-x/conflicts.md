# RuleForge conflict report

These 2624 entries were evaluated by the business-priority resolver.
Exact conflicts use security, explicit override, specificity, category semantics and same-category source priority; semantic overlaps retain both rules and record first-match ordering.
Conflicts that match none of these priorities remain unresolved and are excluded.

## Summary

- exact-policy: 393
- semantic-overlap: 2231
- resolved: 2624
- blackmatrix-preferred: 0
- source-preferred: 0
- direct-preferred: 0
- specific-preferred: 0
- category-preferred: 291
- value-category-preferred: 72
- protective-reject: 29
- fallback: 0
- ordered-overlap: 2231
- unresolved: 0

## direct-exception ↔ reject

### 1. exact-policy / same-rule-different-policy
- left: `HOST,vi.l.qq.com -> direct (rulego-direct-plus)`
- right: `HOST,vi.l.qq.com -> reject (awavenue-ads)`
- decision: `prefer-direct-exception` -> `HOST,vi.l.qq.com -> direct (rulego-direct-plus)` (An explicit direct-exception may override reject.)

### 2. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.appsflyer.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,appsflyer.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,app.appsflyer.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 3. semantic-overlap / host-inside-host-suffix
- left: `HOST,bdtj.tagtic.cn -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,tagtic.cn -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,bdtj.tagtic.cn -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 4. semantic-overlap / host-inside-host-suffix
- left: `HOST,fairplay.l.qq.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,l.qq.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,fairplay.l.qq.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 5. semantic-overlap / host-inside-host-suffix
- left: `HOST,livew.l.qq.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,l.qq.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,livew.l.qq.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 6. semantic-overlap / host-inside-host-suffix
- left: `HOST,vd.l.qq.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,l.qq.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,vd.l.qq.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 7. semantic-overlap / host-inside-host-suffix
- left: `HOST,vi.l.qq.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,l.qq.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,vi.l.qq.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 8. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

### 9. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

## direct-exception ↔ privacy

### 10. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.adjust.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,adjust.com -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST,app.adjust.com -> direct (rulego-direct-plus)` (Both rules are retained. An explicit direct-exception may override reject.)

## direct-exception ↔ google

### 11. exact-policy / same-rule-different-policy
- left: `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)`
- right: `HOST,clientservices.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)` (The configured business-category priority applies to this exact conflict.)

### 12. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,blog.google -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,blog.google -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST-SUFFIX,blog.google -> direct (rulego-direct-plus)` (The configured business-category priority applies to this exact conflict.)

### 13. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,googletraveladservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)` (The configured business-category priority applies to this exact conflict.)

### 14. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,googletraveladservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)` (The configured business-category priority applies to this exact conflict.)

### 15. semantic-overlap / host-inside-host-suffix
- left: `HOST,ci.android.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,android.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,ci.android.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 16. semantic-overlap / host-inside-host-suffix
- left: `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,clientservices.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 17. semantic-overlap / host-inside-host-suffix
- left: `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 18. semantic-overlap / host-inside-host-suffix
- left: `HOST,dl.google.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,dl.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,dl.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 19. semantic-overlap / host-inside-host-suffix
- left: `HOST,dl.google.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,dl.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 20. semantic-overlap / host-inside-host-suffix
- left: `HOST,dl.l.google.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,dl.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,dl.l.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 21. semantic-overlap / host-inside-host-suffix
- left: `HOST,dl.l.google.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,dl.l.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 22. semantic-overlap / host-inside-host-suffix
- left: `HOST,update.googleapis.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,update.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,update.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 23. semantic-overlap / host-inside-host-suffix
- left: `HOST,update.googleapis.com -> direct (rulego-direct-plus)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,update.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 24. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,blog.google -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,blog.google -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 25. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 26. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,dl.google.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,dl.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 27. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,dl.l.google.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,dl.l.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 28. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,update.googleapis.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,update.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 29. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 30. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## direct-exception ↔ microsoft

### 31. semantic-overlap / host-inside-host-suffix
- left: `HOST,ctldl.windowsupdate.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,ctldl.windowsupdate.com -> direct (custom-direct-exception)`
- decision: `ordered-overlap` -> `HOST,ctldl.windowsupdate.com -> 微软服务 (blackmatrix-microsoft)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 32. semantic-overlap / host-inside-host-suffix
- left: `HOST,officecdn.microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officecdn.microsoft.com -> direct (custom-direct-exception)`
- decision: `ordered-overlap` -> `HOST,officecdn.microsoft.com -> 微软服务 (blackmatrix-microsoft)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 33. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ctldl.windowsupdate.com -> direct (custom-direct-exception)`
- right: `HOST-SUFFIX,windowsupdate.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ctldl.windowsupdate.com -> direct (custom-direct-exception)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 34. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officecdn.microsoft.com -> direct (custom-direct-exception)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,officecdn.microsoft.com -> direct (custom-direct-exception)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 35. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officecdn.microsoft.com -> direct (custom-direct-exception)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,officecdn.microsoft.com -> direct (custom-direct-exception)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## direct-exception ↔ proxy

### 36. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,blog.google -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,blog.google -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 37. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,clientservices.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 38. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,dl.google.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,dl.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 39. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,dl.l.google.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,dl.l.google.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 40. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,update.googleapis.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST,update.googleapis.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 41. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 42. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices-cn.com -> direct (rulego-direct-plus)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## reject ↔ ai

### 43. exact-policy / same-rule-different-policy
- left: `HOST,api.statsig.com -> reject (awavenue-ads)`
- right: `HOST,api.statsig.com -> AI (rulego-ai-supplement)`
- decision: `prefer-reject` -> `HOST,api.statsig.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ youtube

### 44. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.youtube.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ads.youtube.com -> YouTube (metacubex-youtube)`
- decision: `ordered-overlap` -> `HOST,ads.youtube.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 45. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.youtube.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youtube.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,ads.youtube.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 46. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST,ads.youtube.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,ads.youtube.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ spotify

### 47. exact-policy / same-rule-different-policy
- left: `HOST,adstudio-assets.scdn.co -> reject (awavenue-ads)`
- right: `HOST,adstudio-assets.scdn.co -> 国际媒体 (metacubex-spotify)`
- decision: `prefer-reject` -> `HOST,adstudio-assets.scdn.co -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 48. semantic-overlap / host-inside-host-suffix
- left: `HOST,adstudio-assets.scdn.co -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,scdn.co -> 国际媒体 (blackmatrix-spotify)`
- decision: `ordered-overlap` -> `HOST,adstudio-assets.scdn.co -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 49. semantic-overlap / host-inside-host-suffix
- left: `HOST,heads-ak.spotify.com.edgesuite.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,spotify.com.edgesuite.net -> 国际媒体 (metacubex-spotify)`
- decision: `ordered-overlap` -> `HOST,heads-ak.spotify.com.edgesuite.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 50. semantic-overlap / host-inside-host-suffix
- left: `HOST,heads-fa.spotify.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,spotify.com -> 国际媒体 (blackmatrix-spotify)`
- decision: `ordered-overlap` -> `HOST,heads-fa.spotify.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 51. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,spotify -> 国际媒体 (blackmatrix-spotify)`
- right: `HOST,heads-ak.spotify.com.edgesuite.net -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,heads-ak.spotify.com.edgesuite.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 52. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,spotify -> 国际媒体 (blackmatrix-spotify)`
- right: `HOST,heads-fa.spotify.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,heads-fa.spotify.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ apple-cn

### 53. exact-policy / same-rule-different-policy
- left: `HOST,iadsdk.apple.com -> reject (awavenue-ads)`
- right: `HOST,iadsdk.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `prefer-reject` -> `HOST,iadsdk.apple.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 54. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadsdk.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,iadsdk.apple.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iadsdk.apple.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ apple

### 55. exact-policy / same-rule-different-policy
- left: `HOST,iadsdk.apple.com -> reject (awavenue-ads)`
- right: `HOST,iadsdk.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-reject` -> `HOST,iadsdk.apple.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 56. semantic-overlap / host-inside-host-suffix
- left: `HOST,api-adservices.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,api-adservices.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 57. semantic-overlap / host-inside-host-suffix
- left: `HOST,books-analytics-events.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,books-analytics-events.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 58. semantic-overlap / host-inside-host-suffix
- left: `HOST,iad.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iad.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 59. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadcontent.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iadcontent.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 60. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadctest.qwapi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qwapi.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iadctest.qwapi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 61. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadmoo.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iadmoo.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 62. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadsdk.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,iadsdk.apple.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iadsdk.apple.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 63. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadsdk.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iadsdk.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 64. semantic-overlap / host-inside-host-suffix
- left: `HOST,metrics.icloud.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,metrics.icloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 65. semantic-overlap / host-inside-host-suffix
- left: `HOST,metrics.mzstatic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,metrics.mzstatic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 66. semantic-overlap / host-inside-host-suffix
- left: `HOST,notes-analytics-events.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,notes-analytics-events.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 67. semantic-overlap / host-inside-host-suffix
- left: `HOST,proxy.advp.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,proxy.advp.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 68. semantic-overlap / host-inside-host-suffix
- left: `HOST,securemetrics.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,securemetrics.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 69. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-analytics-events.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,weather-analytics-events.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 70. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,iadsdk.apple.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iadsdk.apple.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ social

### 71. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,ads-twitter.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ads-twitter.com -> 全球加速 (blackmatrix-social-twitter)`
- decision: `prefer-reject` -> `HOST-SUFFIX,ads-twitter.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 72. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads-api.twitter.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,twitter.com -> 全球加速 (blackmatrix-social-twitter)`
- decision: `ordered-overlap` -> `HOST,ads-api.twitter.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 73. semantic-overlap / host-inside-host-suffix
- left: `HOST,an.facebook.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,facebook.com -> 全球加速 (blackmatrix-social-facebook)`
- decision: `ordered-overlap` -> `HOST,an.facebook.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 74. semantic-overlap / host-inside-host-suffix
- left: `HOST,events.reddit.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,reddit.com -> 全球加速 (blackmatrix-social-reddit)`
- decision: `ordered-overlap` -> `HOST,events.reddit.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 75. semantic-overlap / host-inside-host-suffix
- left: `HOST,events.redditmedia.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,redditmedia.com -> 全球加速 (blackmatrix-social-reddit)`
- decision: `ordered-overlap` -> `HOST,events.redditmedia.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 76. semantic-overlap / host-inside-host-suffix
- left: `HOST,static.ads-twitter.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,ads-twitter.com -> 全球加速 (blackmatrix-social-twitter)`
- decision: `ordered-overlap` -> `HOST,static.ads-twitter.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 77. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ad.daum.net -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,daum.net -> 全球加速 (blackmatrix-social-kakaotalk)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ad.daum.net -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 78. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ad.g.daum.net -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,daum.net -> 全球加速 (blackmatrix-social-kakaotalk)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ad.g.daum.net -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 79. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,twitter -> 全球加速 (blackmatrix-social-twitter)`
- right: `HOST-SUFFIX,ads-twitter.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads-twitter.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 80. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,twitter -> 全球加速 (blackmatrix-social-twitter)`
- right: `HOST,ads-api.twitter.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,ads-api.twitter.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 81. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,twitter -> 全球加速 (blackmatrix-social-twitter)`
- right: `HOST,static.ads-twitter.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,static.ads-twitter.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 82. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,facebook -> 全球加速 (blackmatrix-social-facebook)`
- right: `HOST,an.facebook.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,an.facebook.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ google

### 83. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,admob.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,admob.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-reject` -> `HOST-SUFFIX,admob.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 84. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,doubleclick.net -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,doubleclick.net -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-reject` -> `HOST-SUFFIX,doubleclick.net -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 85. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googleadservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-reject` -> `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 86. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googlesyndication.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-reject` -> `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 87. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googletagservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-reject` -> `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 88. exact-policy / same-rule-different-policy
- left: `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)`
- right: `HOST,crashlyticsreports-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 89. exact-policy / same-rule-different-policy
- left: `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)`
- right: `HOST,firebaselogging-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 90. exact-policy / same-rule-different-policy
- left: `HOST,googletagservices-cn.com -> reject (awavenue-ads)`
- right: `HOST,googletagservices-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,googletagservices-cn.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 91. exact-policy / same-rule-different-policy
- left: `HOST,googleadservices-cn.com -> reject (awavenue-ads)`
- right: `HOST,googleadservices-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,googleadservices-cn.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 92. exact-policy / same-rule-different-policy
- left: `HOST,adservice.google.com -> reject (awavenue-ads)`
- right: `HOST,adservice.google.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,adservice.google.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 93. exact-policy / same-rule-different-policy
- left: `HOST,google-analytics.com -> reject (awavenue-ads)`
- right: `HOST,google-analytics.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,google-analytics.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 94. exact-policy / same-rule-different-policy
- left: `HOST,googleadservices.com -> reject (awavenue-ads)`
- right: `HOST,googleadservices.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,googleadservices.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 95. exact-policy / same-rule-different-policy
- left: `HOST,app-measurement.com -> reject (awavenue-ads)`
- right: `HOST,app-measurement.com -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,app-measurement.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 96. exact-policy / same-rule-different-policy
- left: `HOST,doubleclick-cn.net -> reject (awavenue-ads)`
- right: `HOST,doubleclick-cn.net -> 谷歌服务 (restore-published-google)`
- decision: `prefer-reject` -> `HOST,doubleclick-cn.net -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 97. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.doubleclick.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,doubleclick.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,ad.doubleclick.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 98. semantic-overlap / host-inside-host-suffix
- left: `HOST,adclick.g.doubleclick.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,doubleclick.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,adclick.g.doubleclick.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 99. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.google.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,google.cn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,ads.google.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 100. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsense.google.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,google.cn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,adsense.google.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 101. semantic-overlap / host-inside-host-suffix
- left: `HOST,adservice.google.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,adservice.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,adservice.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 102. semantic-overlap / host-inside-host-suffix
- left: `HOST,adservice.google.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,adservice.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 103. semantic-overlap / host-inside-host-suffix
- left: `HOST,afs.googlesyndication.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googlesyndication.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,afs.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 104. semantic-overlap / host-inside-host-suffix
- left: `HOST,app-measurement.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,app-measurement.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,app-measurement.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 105. semantic-overlap / host-inside-host-suffix
- left: `HOST,click.googleanalytics.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googleanalytics.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,click.googleanalytics.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 106. semantic-overlap / host-inside-host-suffix
- left: `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,crashlyticsreports-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 107. semantic-overlap / host-inside-host-suffix
- left: `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 108. semantic-overlap / host-inside-host-suffix
- left: `HOST,doubleclick-cn.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,doubleclick-cn.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,doubleclick-cn.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 109. semantic-overlap / host-inside-host-suffix
- left: `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 110. semantic-overlap / host-inside-host-suffix
- left: `HOST,google-analytics.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,google-analytics.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,google-analytics.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 111. semantic-overlap / host-inside-host-suffix
- left: `HOST,googleads.g.doubleclick-cn.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,doubleclick-cn.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,googleads.g.doubleclick-cn.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 112. semantic-overlap / host-inside-host-suffix
- left: `HOST,googleads.g.doubleclick.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,doubleclick.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,googleads.g.doubleclick.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 113. semantic-overlap / host-inside-host-suffix
- left: `HOST,googleadservices-cn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googleadservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,googleadservices-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 114. semantic-overlap / host-inside-host-suffix
- left: `HOST,googleadservices.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 115. semantic-overlap / host-inside-host-suffix
- left: `HOST,googleadservices.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googleadservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,googleadservices.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 116. semantic-overlap / host-inside-host-suffix
- left: `HOST,googletagservices-cn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googletagservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,googletagservices-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 117. semantic-overlap / host-inside-host-suffix
- left: `HOST,ogads-pa.clients6.google.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,ogads-pa.clients6.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 118. semantic-overlap / host-inside-host-suffix
- left: `HOST,pagead2.googleadservices.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googleadservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,pagead2.googleadservices.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 119. semantic-overlap / host-inside-host-suffix
- left: `HOST,pagead2.googlesyndication.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googlesyndication.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,pagead2.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 120. semantic-overlap / host-inside-host-suffix
- left: `HOST,securepubads.g.doubleclick.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,doubleclick.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,securepubads.g.doubleclick.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 121. semantic-overlap / host-inside-host-suffix
- left: `HOST,tpc.googlesyndication-cn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googlesyndication-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,tpc.googlesyndication-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 122. semantic-overlap / host-inside-host-suffix
- left: `HOST,tpc.googlesyndication.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,googlesyndication.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,tpc.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 123. semantic-overlap / host-inside-host-suffix
- left: `HOST,googlesyndication.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 124. semantic-overlap / host-inside-host-suffix
- left: `HOST,googletagservices.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 125. semantic-overlap / host-inside-host-suffix
- left: `HOST,doubleclick.net -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,doubleclick.net -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,doubleclick.net -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 126. semantic-overlap / host-inside-host-suffix
- left: `HOST,c.admob.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,admob.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,admob.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 127. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,admob.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,c.admob.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,admob.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 128. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googleadservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 129. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googleadservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 130. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googletraveladservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 131. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,googletraveladservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 132. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST,googleadservices-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 133. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST,adservice.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 134. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST,googleadservices.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 135. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,adservice.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 136. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 137. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googleadsserving.cn -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadsserving.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 138. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 139. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 140. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,ads.google.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,ads.google.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 141. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,adsense.google.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,adsense.google.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 142. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,adservice.google.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,adservice.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 143. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,afs.googlesyndication.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,afs.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 144. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,click.googleanalytics.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,click.googleanalytics.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 145. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 146. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 147. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,google-analytics.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,google-analytics.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 148. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,googleads.g.doubleclick-cn.net -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleads.g.doubleclick-cn.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 149. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,googleads.g.doubleclick.net -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleads.g.doubleclick.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 150. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,googleadservices-cn.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleadservices-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 151. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,googleadservices.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleadservices.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 152. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,googletagservices-cn.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googletagservices-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 153. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,lh3.googleadsserving.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,lh3.googleadsserving.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 154. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,ogads-pa.clients6.google.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,ogads-pa.clients6.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 155. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,pagead2.googleadservices.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,pagead2.googleadservices.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 156. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,pagead2.googlesyndication.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,pagead2.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 157. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,tpc.googlesyndication-cn.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,tpc.googlesyndication-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 158. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,tpc.googlesyndication.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,tpc.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ microsoft

### 159. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,localytics.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,localytics.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `prefer-reject` -> `HOST-SUFFIX,localytics.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 160. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,msads.net -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msads.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `prefer-reject` -> `HOST-SUFFIX,msads.net -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 161. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobileads.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,mobileads.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 162. semantic-overlap / host-inside-host-suffix
- left: `HOST,browser.events.data.msn.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,msn.cn -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,browser.events.data.msn.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 163. semantic-overlap / host-inside-host-suffix
- left: `HOST,browser.events.data.msn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,browser.events.data.msn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 164. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobile.events.data.microsoft.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,mobile.events.data.microsoft.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 165. semantic-overlap / host-inside-host-suffix
- left: `HOST,outlookads.live.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,live.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,outlookads.live.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 166. semantic-overlap / host-inside-host-suffix
- left: `HOST,watson.microsoft.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,watson.microsoft.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 167. semantic-overlap / host-inside-host-suffix
- left: `HOST,watson.telemetry.microsoft.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,watson.telemetry.microsoft.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 168. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 169. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads1.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads1.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 170. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads2.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads2.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 171. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,bingads.microsoft.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bingads.microsoft.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 172. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,rads.msn.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,rads.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 173. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,bingads.microsoft.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bingads.microsoft.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 174. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,mobile.events.data.microsoft.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,mobile.events.data.microsoft.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 175. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,watson.microsoft.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,watson.microsoft.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 176. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,watson.telemetry.microsoft.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,watson.telemetry.microsoft.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ global-media

### 177. semantic-overlap / host-inside-host-suffix
- left: `HOST,abema-adx.ameba.jp -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ameba.jp -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,abema-adx.ameba.jp -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 178. semantic-overlap / host-inside-host-suffix
- left: `HOST,adserver.pandora.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,pandora.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,adserver.pandora.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 179. semantic-overlap / host-inside-host-suffix
- left: `HOST,appnext.hs.llnwd.net -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,llnwd.net -> 国际媒体 (blackmatrix-global-media-amazon-prime-video)`
- decision: `ordered-overlap` -> `HOST,appnext.hs.llnwd.net -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 180. semantic-overlap / host-inside-host-suffix
- left: `HOST,itad.linetv.tw -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,linetv.tw -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,itad.linetv.tw -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 181. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.youtube.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youtube.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,ads.youtube.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 182. semantic-overlap / host-inside-host-suffix
- left: `HOST,analytics.tiktok.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tiktok.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,analytics.tiktok.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 183. semantic-overlap / host-inside-host-suffix
- left: `HOST,business-api.tiktok.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tiktok.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,business-api.tiktok.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 184. semantic-overlap / host-inside-host-suffix
- left: `HOST,edge.ads.twitch.tv -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,twitch.tv -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,edge.ads.twitch.tv -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 185. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.byteoversea.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,byteoversea.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,log.byteoversea.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 186. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-01.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-01.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 187. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-02.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-02.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 188. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-03.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-03.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 189. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-04.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-04.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 190. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-05.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-05.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 191. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-06.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-06.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 192. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,braze.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,iad-08.braze.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,iad-08.braze.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 193. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,spotify.com -> 国际媒体 (rulego-global-media)`
- right: `HOST,heads-ak.spotify.com.edgesuite.net -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,heads-ak.spotify.com.edgesuite.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 194. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,spotify.com -> 国际媒体 (rulego-global-media)`
- right: `HOST,heads-fa.spotify.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,heads-fa.spotify.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ wechat

### 195. exact-policy / same-rule-different-policy
- left: `HOST,apd-pcdnwxlogin.teg.tencent-cloud.net -> reject (awavenue-ads)`
- right: `HOST,apd-pcdnwxlogin.teg.tencent-cloud.net -> direct (blackmatrix-wechat)`
- decision: `prefer-reject` -> `HOST,apd-pcdnwxlogin.teg.tencent-cloud.net -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 196. semantic-overlap / host-inside-host-suffix
- left: `HOST,badjs.weixinbridge.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weixinbridge.com -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,badjs.weixinbridge.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 197. semantic-overlap / host-inside-host-suffix
- left: `HOST,gvideo.qpic.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qpic.cn -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,gvideo.qpic.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 198. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxa.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxs.qq.com -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,wxa.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 199. semantic-overlap / host-inside-host-suffix
- left: `HOST,wximg.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxs.qq.com -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,wximg.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 200. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsmw.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxs.qq.com -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,wxsmw.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 201. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsnsdy.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxs.qq.com -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,wxsnsdy.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 202. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsnsdythumb.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxs.qq.com -> direct (blackmatrix-wechat)`
- decision: `ordered-overlap` -> `HOST,wxsnsdythumb.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ china-services

### 203. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,tanx.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,tanx.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `prefer-reject` -> `HOST-SUFFIX,tanx.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 204. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,yukhj.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yukhj.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `prefer-reject` -> `HOST-SUFFIX,yukhj.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 205. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,duapps.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,duapps.com -> direct (blackmatrix-china-services-baidu)`
- decision: `prefer-reject` -> `HOST-SUFFIX,duapps.com -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 206. semantic-overlap / host-inside-host-suffix
- left: `HOST,vi.l.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,vi.l.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 207. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.12306.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,12306.cn -> direct (blackmatrix-china-services-12306)`
- decision: `ordered-overlap` -> `HOST,ad.12306.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 208. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.ad.xiaomi.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,api.ad.xiaomi.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 209. semantic-overlap / host-inside-host-suffix
- left: `HOST,business-cdn.shouji.sogou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sogou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,business-cdn.shouji.sogou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 210. semantic-overlap / host-inside-host-suffix
- left: `HOST,hc-ssp.sm.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sm.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,hc-ssp.sm.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 211. semantic-overlap / host-inside-host-suffix
- left: `HOST,tunion-api.m.taobao.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,tunion-api.m.taobao.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 212. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.mobile.youku.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ad.mobile.youku.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 213. semantic-overlap / host-inside-host-suffix
- left: `HOST,iyes.youku.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,iyes.youku.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 214. semantic-overlap / host-inside-host-suffix
- left: `HOST,ykad-data.youku.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ykad-data.youku.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 215. semantic-overlap / host-inside-host-suffix
- left: `HOST,optimus-ads.amap.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,amap.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,optimus-ads.amap.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 216. semantic-overlap / host-inside-host-suffix
- left: `HOST,optimus-ads.amap.com.w.alikunlun.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,alikunlun.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,optimus-ads.amap.com.w.alikunlun.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 217. semantic-overlap / host-inside-host-suffix
- left: `HOST,afd.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,afd.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 218. semantic-overlap / host-inside-host-suffix
- left: `HOST,als.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,als.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 219. semantic-overlap / host-inside-host-suffix
- left: `HOST,duclick.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,duclick.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 220. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobads.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,mobads.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 221. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobads-logs.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,mobads-logs.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 222. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobads-pre-config.cdn.bcebos.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,bcebos.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,mobads-pre-config.cdn.bcebos.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 223. semantic-overlap / host-inside-host-suffix
- left: `HOST,nadvideo2.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,nadvideo2.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 224. semantic-overlap / host-inside-host-suffix
- left: `HOST,nsclick.baidu.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,nsclick.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 225. semantic-overlap / host-inside-host-suffix
- left: `HOST,adstore-index-1252524079.file.myqcloud.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,myqcloud.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adstore-index-1252524079.file.myqcloud.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 226. semantic-overlap / host-inside-host-suffix
- left: `HOST,adimg.uve.weibo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,adimg.uve.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 227. semantic-overlap / host-inside-host-suffix
- left: `HOST,adimg.vue.weibo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,adimg.vue.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 228. semantic-overlap / host-inside-host-suffix
- left: `HOST,adstrategy.biz.weibo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,adstrategy.biz.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 229. semantic-overlap / host-inside-host-suffix
- left: `HOST,bootpreload.uve.weibo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,bootpreload.uve.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 230. semantic-overlap / host-inside-host-suffix
- left: `HOST,sax.sina.com.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sina.com.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,sax.sina.com.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 231. semantic-overlap / host-inside-host-suffix
- left: `HOST,saxn.sina.com.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sina.com.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,saxn.sina.com.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 232. semantic-overlap / host-inside-host-suffix
- left: `HOST,saxs.sina.com.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sina.com.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,saxs.sina.com.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 233. semantic-overlap / host-inside-host-suffix
- left: `HOST,u1.img.mobile.sina.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sina.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,u1.img.mobile.sina.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 234. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsmind.apdcdn.tc.qq.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adsmind.apdcdn.tc.qq.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 235. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsmind.gdtimg.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,gdtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adsmind.gdtimg.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 236. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsmind.tc.qq.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adsmind.tc.qq.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 237. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsmind.ugdtimg.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ugdtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adsmind.ugdtimg.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 238. semantic-overlap / host-inside-host-suffix
- left: `HOST,pgdt.gtimg.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,gtimg.cn -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,pgdt.gtimg.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 239. semantic-overlap / host-inside-host-suffix
- left: `HOST,pgdt.gtimg.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,gtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,pgdt.gtimg.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 240. semantic-overlap / host-inside-host-suffix
- left: `HOST,pgdt.ugdtimg.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ugdtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,pgdt.ugdtimg.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 241. semantic-overlap / host-inside-host-suffix
- left: `HOST,splashqqlive.gtimg.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,gtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,splashqqlive.gtimg.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 242. semantic-overlap / host-inside-host-suffix
- left: `HOST,wa.gtimg.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,gtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wa.gtimg.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 243. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.tencentmusic.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,tencentmusic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,ad.tencentmusic.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 244. semantic-overlap / host-inside-host-suffix
- left: `HOST,adstats.tencentmusic.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,tencentmusic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adstats.tencentmusic.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 245. semantic-overlap / host-inside-host-suffix
- left: `HOST,adserviceretry.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adserviceretry.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 246. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.service.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ads.service.kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,ads.service.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 247. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.service.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,ads.service.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 248. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsfile.bssdlbig.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adsfile.bssdlbig.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 249. semantic-overlap / host-inside-host-suffix
- left: `HOST,g.koowo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,koowo.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,g.koowo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 250. semantic-overlap / host-inside-host-suffix
- left: `HOST,kgmobilestat.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,kgmobilestat.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 251. semantic-overlap / host-inside-host-suffix
- left: `HOST,kgmobilestatbak.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,kgmobilestatbak.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 252. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobilelog.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,mobilelog.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 253. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobilead.kuwo.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kuwo.cn -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,mobilead.kuwo.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 254. semantic-overlap / host-inside-host-suffix
- left: `HOST,rich.kuwo.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kuwo.cn -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,rich.kuwo.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 255. semantic-overlap / host-inside-host-suffix
- left: `HOST,tmead.y.qq.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tmead.y.qq.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 256. semantic-overlap / host-inside-host-suffix
- left: `HOST,splashimgbssdl.yun.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,splashimgbssdl.yun.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 257. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsfilebssdlbig.tx.kugou.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adsfilebssdlbig.tx.kugou.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 258. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,ad.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 259. semantic-overlap / host-inside-host-suffix
- left: `HOST,adbs.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adbs.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 260. semantic-overlap / host-inside-host-suffix
- left: `HOST,adse.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,adse.ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adse.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 261. semantic-overlap / host-inside-host-suffix
- left: `HOST,adse.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adse.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 262. semantic-overlap / host-inside-host-suffix
- left: `HOST,adse.wsa.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,adse.wsa.ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adse.wsa.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 263. semantic-overlap / host-inside-host-suffix
- left: `HOST,adse.wsa.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adse.wsa.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 264. semantic-overlap / host-inside-host-suffix
- left: `HOST,adbehavior.wsa.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adbehavior.wsa.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 265. semantic-overlap / host-inside-host-suffix
- left: `HOST,adbehavior.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,adbehavior.ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adbehavior.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 266. semantic-overlap / host-inside-host-suffix
- left: `HOST,adbehavior.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adbehavior.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 267. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsebs.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adsebs.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 268. semantic-overlap / host-inside-host-suffix
- left: `HOST,adwbs.ximalaya.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adwbs.ximalaya.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 269. semantic-overlap / host-inside-host-suffix
- left: `HOST,1500020991.vodplayer.wxamedia.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxamedia.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,1500020991.vodplayer.wxamedia.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 270. semantic-overlap / host-inside-host-suffix
- left: `HOST,1500022744.vodplayer.wxamedia.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxamedia.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,1500022744.vodplayer.wxamedia.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 271. semantic-overlap / host-inside-host-suffix
- left: `HOST,1500026601.vodplayer.wxamedia.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,wxamedia.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,1500026601.vodplayer.wxamedia.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 272. semantic-overlap / host-inside-host-suffix
- left: `HOST,a0.app.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,a0.app.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 273. semantic-overlap / host-inside-host-suffix
- left: `HOST,aaid.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,aaid.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 274. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.api.3g.youku.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ad.api.3g.youku.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 275. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.maoyan.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,maoyan.com -> direct (blackmatrix-china-services-meituan)`
- decision: `ordered-overlap` -> `HOST,ad.maoyan.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 276. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.player.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,ad.player.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 277. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,ad.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 278. semantic-overlap / host-inside-host-suffix
- left: `HOST,ad4.sina.com.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sina.com.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,ad4.sina.com.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 279. semantic-overlap / host-inside-host-suffix
- left: `HOST,adash-emas.cn-hangzhou.aliyuncs.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,adash-emas.cn-hangzhou.aliyuncs.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 280. semantic-overlap / host-inside-host-suffix
- left: `HOST,adashbc.ut.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,adashbc.ut.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 281. semantic-overlap / host-inside-host-suffix
- left: `HOST,adashx.m.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,adashx.m.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 282. semantic-overlap / host-inside-host-suffix
- left: `HOST,adashxgc.ut.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,adashxgc.ut.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 283. semantic-overlap / host-inside-host-suffix
- left: `HOST,adbox.sina.com.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sina.com.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,adbox.sina.com.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 284. semantic-overlap / host-inside-host-suffix
- left: `HOST,adcdn.tencentmusic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencentmusic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adcdn.tencentmusic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 285. semantic-overlap / host-inside-host-suffix
- left: `HOST,adclick.tencentmusic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencentmusic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adclick.tencentmusic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 286. semantic-overlap / host-inside-host-suffix
- left: `HOST,addata.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,addata.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 287. semantic-overlap / host-inside-host-suffix
- left: `HOST,adexpo.tencentmusic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencentmusic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adexpo.tencentmusic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 288. semantic-overlap / host-inside-host-suffix
- left: `HOST,adfilter.imtt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adfilter.imtt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 289. semantic-overlap / host-inside-host-suffix
- left: `HOST,adscdn.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,adscdn.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 290. semantic-overlap / host-inside-host-suffix
- left: `HOST,adse.test.ximalaya.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,ximalaya.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adse.test.ximalaya.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 291. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsfile.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adsfile.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 292. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsfilebssdlbig.ali.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adsfilebssdlbig.ali.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 293. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsfileretry.service.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,adsfileretry.service.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 294. semantic-overlap / host-inside-host-suffix
- left: `HOST,adslvfile.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adslvfile.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 295. semantic-overlap / host-inside-host-suffix
- left: `HOST,adstextview.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adstextview.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 296. semantic-overlap / host-inside-host-suffix
- left: `HOST,adstore-1252524079.file.myqcloud.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,myqcloud.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,adstore-1252524079.file.myqcloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 297. semantic-overlap / host-inside-host-suffix
- left: `HOST,adtrack.quark.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,quark.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,adtrack.quark.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 298. semantic-overlap / host-inside-host-suffix
- left: `HOST,adv.sec.intl.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,adv.sec.intl.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 299. semantic-overlap / host-inside-host-suffix
- left: `HOST,adv.sec.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,adv.sec.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 300. semantic-overlap / host-inside-host-suffix
- left: `HOST,adx-open-service.youku.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,adx-open-service.youku.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 301. semantic-overlap / host-inside-host-suffix
- left: `HOST,aegis.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,aegis.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 302. semantic-overlap / host-inside-host-suffix
- left: `HOST,alltbcsp2p.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,alltbcsp2p.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 303. semantic-overlap / host-inside-host-suffix
- left: `HOST,alog.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,alog.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 304. semantic-overlap / host-inside-host-suffix
- left: `HOST,alogsus.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,alogsus.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 305. semantic-overlap / host-inside-host-suffix
- left: `HOST,alogus.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,alogus.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 306. semantic-overlap / host-inside-host-suffix
- left: `HOST,amdcopen.m.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,amdcopen.m.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 307. semantic-overlap / host-inside-host-suffix
- left: `HOST,android.bugly.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,android.bugly.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 308. semantic-overlap / host-inside-host-suffix
- left: `HOST,apd-pcdnwxlogin.teg.tencent-cloud.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencent-cloud.net -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,apd-pcdnwxlogin.teg.tencent-cloud.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 309. semantic-overlap / host-inside-host-suffix
- left: `HOST,apd-pcdnwxnat.teg.tencent-cloud.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencent-cloud.net -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,apd-pcdnwxnat.teg.tencent-cloud.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 310. semantic-overlap / host-inside-host-suffix
- left: `HOST,apd-pcdnwxstat.teg.tencent-cloud.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencent-cloud.net -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,apd-pcdnwxstat.teg.tencent-cloud.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 311. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.installer.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,api.installer.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 312. semantic-overlap / host-inside-host-suffix
- left: `HOST,appcfg.v.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,appcfg.v.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 313. semantic-overlap / host-inside-host-suffix
- left: `HOST,applog-perf.uc.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,uc.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,applog-perf.uc.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 314. semantic-overlap / host-inside-host-suffix
- left: `HOST,applog.lc.quark.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,quark.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,applog.lc.quark.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 315. semantic-overlap / host-inside-host-suffix
- left: `HOST,applog.uc.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,uc.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,applog.uc.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 316. semantic-overlap / host-inside-host-suffix
- left: `HOST,aspect-upush.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,aspect-upush.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 317. semantic-overlap / host-inside-host-suffix
- left: `HOST,audid-api.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,audid-api.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 318. semantic-overlap / host-inside-host-suffix
- left: `HOST,audid.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,audid.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 319. semantic-overlap / host-inside-host-suffix
- left: `HOST,baichuan-sdk.alicdn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,alicdn.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,baichuan-sdk.alicdn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 320. semantic-overlap / host-inside-host-suffix
- left: `HOST,baichuan-sdk.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,baichuan-sdk.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 321. semantic-overlap / host-inside-host-suffix
- left: `HOST,beacon-api.aliyuncs.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,beacon-api.aliyuncs.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 322. semantic-overlap / host-inside-host-suffix
- left: `HOST,beacon.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,beacon.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 323. semantic-overlap / host-inside-host-suffix
- left: `HOST,beaconcdn.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,beaconcdn.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 324. semantic-overlap / host-inside-host-suffix
- left: `HOST,bes-mtj.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,bes-mtj.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 325. semantic-overlap / host-inside-host-suffix
- left: `HOST,bgg.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,bgg.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 326. semantic-overlap / host-inside-host-suffix
- left: `HOST,biz.weibo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,biz.weibo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 327. semantic-overlap / host-inside-host-suffix
- left: `HOST,bsrv.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,bsrv.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 328. semantic-overlap / host-inside-host-suffix
- left: `HOST,c.gj.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,c.gj.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 329. semantic-overlap / host-inside-host-suffix
- left: `HOST,c2.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,c2.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 330. semantic-overlap / host-inside-host-suffix
- left: `HOST,canvas-cdn.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,canvas-cdn.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 331. semantic-overlap / host-inside-host-suffix
- left: `HOST,cbjs.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,cbjs.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 332. semantic-overlap / host-inside-host-suffix
- left: `HOST,ccc-x.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,ccc-x.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 333. semantic-overlap / host-inside-host-suffix
- left: `HOST,ccs.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ccs.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 334. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn-ads.oss-cn-shanghai.aliyuncs.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,cdn-ads.oss-cn-shanghai.aliyuncs.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 335. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn.ynuf.aliapp.org -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliapp.org -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,cdn.ynuf.aliapp.org -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 336. semantic-overlap / host-inside-host-suffix
- left: `HOST,cfg.imtt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,cfg.imtt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 337. semantic-overlap / host-inside-host-suffix
- left: `HOST,chat1.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,chat1.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 338. semantic-overlap / host-inside-host-suffix
- left: `HOST,client-upload.cn-shanghai.log.aliyuncs.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,client-upload.cn-shanghai.log.aliyuncs.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 339. semantic-overlap / host-inside-host-suffix
- left: `HOST,cnlogs.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,cnlogs.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 340. semantic-overlap / host-inside-host-suffix
- left: `HOST,cnlogs.umengcloud.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umengcloud.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,cnlogs.umengcloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 341. semantic-overlap / host-inside-host-suffix
- left: `HOST,cnzz.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,cnzz.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,cnzz.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 342. semantic-overlap / host-inside-host-suffix
- left: `HOST,collect.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,collect.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 343. semantic-overlap / host-inside-host-suffix
- left: `HOST,commdata.v.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,commdata.v.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 344. semantic-overlap / host-inside-host-suffix
- left: `HOST,cpro.baidustatic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidustatic.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,cpro.baidustatic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 345. semantic-overlap / host-inside-host-suffix
- left: `HOST,crash2.zhihu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,zhihu.com -> direct (blackmatrix-china-services-zhihu)`
- decision: `ordered-overlap` -> `HOST,crash2.zhihu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 346. semantic-overlap / host-inside-host-suffix
- left: `HOST,data-sdk-uuid-log.d.meituan.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,meituan.net -> direct (blackmatrix-china-services-meituan)`
- decision: `ordered-overlap` -> `HOST,data-sdk-uuid-log.d.meituan.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 347. semantic-overlap / host-inside-host-suffix
- left: `HOST,data.mistat.india.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,data.mistat.india.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 348. semantic-overlap / host-inside-host-suffix
- left: `HOST,data.mistat.rus.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,data.mistat.rus.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 349. semantic-overlap / host-inside-host-suffix
- left: `HOST,data.mistat.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,data.mistat.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 350. semantic-overlap / host-inside-host-suffix
- left: `HOST,datacollection.uve.weibo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,datacollection.uve.weibo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 351. semantic-overlap / host-inside-host-suffix
- left: `HOST,diagnosis.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,diagnosis.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 352. semantic-overlap / host-inside-host-suffix
- left: `HOST,dsp-x.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,dsp-x.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 353. semantic-overlap / host-inside-host-suffix
- left: `HOST,du-app.cn-hangzhou.log.aliyuncs.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,du-app.cn-hangzhou.log.aliyuncs.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 354. semantic-overlap / host-inside-host-suffix
- left: `HOST,dualstack-logs.amap.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,amap.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,dualstack-logs.amap.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 355. semantic-overlap / host-inside-host-suffix
- left: `HOST,dxp.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,dxp.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 356. semantic-overlap / host-inside-host-suffix
- left: `HOST,dyp2p-ali.douyucdn.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,douyucdn.cn -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,dyp2p-ali.douyucdn.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 357. semantic-overlap / host-inside-host-suffix
- left: `HOST,dyp2p-hw.douyucdn.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,douyucdn.cn -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,dyp2p-hw.douyucdn.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 358. semantic-overlap / host-inside-host-suffix
- left: `HOST,e.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,e.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 359. semantic-overlap / host-inside-host-suffix
- left: `HOST,eclick.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,eclick.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 360. semantic-overlap / host-inside-host-suffix
- left: `HOST,ef-dongfeng.tanx.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tanx.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ef-dongfeng.tanx.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 361. semantic-overlap / host-inside-host-suffix
- left: `HOST,entry.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,entry.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 362. semantic-overlap / host-inside-host-suffix
- left: `HOST,errlog.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,errlog.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 363. semantic-overlap / host-inside-host-suffix
- left: `HOST,errlogos.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,errlogos.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 364. semantic-overlap / host-inside-host-suffix
- left: `HOST,errnewlog.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,errnewlog.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 365. semantic-overlap / host-inside-host-suffix
- left: `HOST,errnewlogos.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,errnewlogos.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 366. semantic-overlap / host-inside-host-suffix
- left: `HOST,fclog.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,fclog.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 367. semantic-overlap / host-inside-host-suffix
- left: `HOST,feed-image.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,feed-image.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 368. semantic-overlap / host-inside-host-suffix
- left: `HOST,file.daihuo.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,file.daihuo.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 369. semantic-overlap / host-inside-host-suffix
- left: `HOST,fxgate.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,fxgate.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 370. semantic-overlap / host-inside-host-suffix
- left: `HOST,globalapi.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,globalapi.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 371. semantic-overlap / host-inside-host-suffix
- left: `HOST,gw5.push.mcp.weibo.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weibo.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,gw5.push.mcp.weibo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 372. semantic-overlap / host-inside-host-suffix
- left: `HOST,gw6.push.mcp.weibo.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weibo.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,gw6.push.mcp.weibo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 373. semantic-overlap / host-inside-host-suffix
- left: `HOST,h-adashx.ut.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,h-adashx.ut.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 374. semantic-overlap / host-inside-host-suffix
- left: `HOST,h.trace.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,h.trace.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 375. semantic-overlap / host-inside-host-suffix
- left: `HOST,hm.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,hm.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 376. semantic-overlap / host-inside-host-suffix
- left: `HOST,hmma.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,hmma.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 377. semantic-overlap / host-inside-host-suffix
- left: `HOST,httpdns.bcelive.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,bcelive.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,httpdns.bcelive.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 378. semantic-overlap / host-inside-host-suffix
- left: `HOST,huichuan-mc.sm.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sm.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,huichuan-mc.sm.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 379. semantic-overlap / host-inside-host-suffix
- left: `HOST,huichuan.sm.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sm.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,huichuan.sm.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 380. semantic-overlap / host-inside-host-suffix
- left: `HOST,huodong.weibo.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weibo.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,huodong.weibo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 381. semantic-overlap / host-inside-host-suffix
- left: `HOST,hybrid.miniapp.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,hybrid.miniapp.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 382. semantic-overlap / host-inside-host-suffix
- left: `HOST,ifs.tanx.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tanx.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ifs.tanx.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 383. semantic-overlap / host-inside-host-suffix
- left: `HOST,ii.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,ii.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 384. semantic-overlap / host-inside-host-suffix
- left: `HOST,image-ad.sm.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sm.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,image-ad.sm.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 385. semantic-overlap / host-inside-host-suffix
- left: `HOST,img-x.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,img-x.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 386. semantic-overlap / host-inside-host-suffix
- left: `HOST,img.adnyg.com.w.kunlungr.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kunlungr.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,img.adnyg.com.w.kunlungr.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 387. semantic-overlap / host-inside-host-suffix
- left: `HOST,img2.360buyimg.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,360buyimg.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,img2.360buyimg.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 388. semantic-overlap / host-inside-host-suffix
- left: `HOST,ios.bugly.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,ios.bugly.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 389. semantic-overlap / host-inside-host-suffix
- left: `HOST,janapi.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,janapi.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 390. semantic-overlap / host-inside-host-suffix
- left: `HOST,jpush.html5.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,jpush.html5.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 391. semantic-overlap / host-inside-host-suffix
- left: `HOST,jswebcollects.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,jswebcollects.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 392. semantic-overlap / host-inside-host-suffix
- left: `HOST,kde.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,kde.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 393. semantic-overlap / host-inside-host-suffix
- left: `HOST,kepler.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,kepler.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 394. semantic-overlap / host-inside-host-suffix
- left: `HOST,knicks.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,knicks.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 395. semantic-overlap / host-inside-host-suffix
- left: `HOST,kwpush.kuwo.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kuwo.cn -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,kwpush.kuwo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 396. semantic-overlap / host-inside-host-suffix
- left: `HOST,lives.l.ott.video.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,lives.l.ott.video.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 397. semantic-overlap / host-inside-host-suffix
- left: `HOST,livewebbs2pcdn.msstatic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,msstatic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,livewebbs2pcdn.msstatic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 398. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,log.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 399. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.kuwo.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kuwo.cn -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,log.kuwo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 400. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.stat.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,log.stat.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 401. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.tbs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,log.tbs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 402. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.web.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,log.web.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 403. semantic-overlap / host-inside-host-suffix
- left: `HOST,logs.amap.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,amap.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,logs.amap.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 404. semantic-overlap / host-inside-host-suffix
- left: `HOST,logtj.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,logtj.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 405. semantic-overlap / host-inside-host-suffix
- left: `HOST,logupdate.avlyun.sec.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,logupdate.avlyun.sec.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 406. semantic-overlap / host-inside-host-suffix
- left: `HOST,logwebs.kugou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,kugou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,logwebs.kugou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 407. semantic-overlap / host-inside-host-suffix
- left: `HOST,lookup.api.bsb.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,lookup.api.bsb.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 408. semantic-overlap / host-inside-host-suffix
- left: `HOST,luimg.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,luimg.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 409. semantic-overlap / host-inside-host-suffix
- left: `HOST,m.atm.youku.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,m.atm.youku.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 410. semantic-overlap / host-inside-host-suffix
- left: `HOST,mapi.m.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,mapi.m.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 411. semantic-overlap / host-inside-host-suffix
- left: `HOST,masdkv6.3g.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,masdkv6.3g.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 412. semantic-overlap / host-inside-host-suffix
- left: `HOST,mazu.m.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,mazu.m.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 413. semantic-overlap / host-inside-host-suffix
- left: `HOST,mi.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,mi.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 414. semantic-overlap / host-inside-host-suffix
- left: `HOST,miav-cse.avlyun.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miav-cse.avlyun.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,miav-cse.avlyun.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 415. semantic-overlap / host-inside-host-suffix
- left: `HOST,mini-prog-drm.vodplayvideo.net -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,vodplayvideo.net -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,mini-prog-drm.vodplayvideo.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 416. semantic-overlap / host-inside-host-suffix
- left: `HOST,miui-fxcse.avlyun.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui-fxcse.avlyun.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,miui-fxcse.avlyun.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 417. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobilelog.upqzfile.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,upqzfile.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,mobilelog.upqzfile.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 418. semantic-overlap / host-inside-host-suffix
- left: `HOST,monitor.music.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,monitor.music.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 419. semantic-overlap / host-inside-host-suffix
- left: `HOST,monitor.uu.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,monitor.uu.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 420. semantic-overlap / host-inside-host-suffix
- left: `HOST,mtj.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,mtj.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 421. semantic-overlap / host-inside-host-suffix
- left: `HOST,notify.sec.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,notify.sec.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 422. semantic-overlap / host-inside-host-suffix
- left: `HOST,o2o.api.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,o2o.api.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 423. semantic-overlap / host-inside-host-suffix
- left: `HOST,orbit.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,orbit.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 424. semantic-overlap / host-inside-host-suffix
- left: `HOST,oth.eve.mdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,oth.eve.mdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 425. semantic-overlap / host-inside-host-suffix
- left: `HOST,oth.str.mdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,oth.str.mdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 426. semantic-overlap / host-inside-host-suffix
- left: `HOST,p.l.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,p.l.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 427. semantic-overlap / host-inside-host-suffix
- left: `HOST,p2pchunk-table.douyucdn.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,douyucdn.cn -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,p2pchunk-table.douyucdn.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 428. semantic-overlap / host-inside-host-suffix
- left: `HOST,p2plive-ali.douyucdn.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,douyucdn.cn -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,p2plive-ali.douyucdn.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 429. semantic-overlap / host-inside-host-suffix
- left: `HOST,p2pupdate.gamedl.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,p2pupdate.gamedl.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 430. semantic-overlap / host-inside-host-suffix
- left: `HOST,p2pupgrade.gamedl.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,p2pupgrade.gamedl.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 431. semantic-overlap / host-inside-host-suffix
- left: `HOST,pcdn.xmcdn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xmcdn.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,pcdn.xmcdn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 432. semantic-overlap / host-inside-host-suffix
- left: `HOST,pcm-img.zhls.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,pcm-img.zhls.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 433. semantic-overlap / host-inside-host-suffix
- left: `HOST,plbslog.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,plbslog.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 434. semantic-overlap / host-inside-host-suffix
- left: `HOST,pms.mb.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,pms.mb.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 435. semantic-overlap / host-inside-host-suffix
- left: `HOST,pos.baidu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,pos.baidu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 436. semantic-overlap / host-inside-host-suffix
- left: `HOST,public.gdtimg.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,gdtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,public.gdtimg.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 437. semantic-overlap / host-inside-host-suffix
- left: `HOST,q.i.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,q.i.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 438. semantic-overlap / host-inside-host-suffix
- left: `HOST,qn-cdnfile1pcdn.msstatic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,msstatic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,qn-cdnfile1pcdn.msstatic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 439. semantic-overlap / host-inside-host-suffix
- left: `HOST,qqdata.ab.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,qqdata.ab.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 440. semantic-overlap / host-inside-host-suffix
- left: `HOST,qzs.gdtimg.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,gdtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,qzs.gdtimg.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 441. semantic-overlap / host-inside-host-suffix
- left: `HOST,report.tencentmusic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,tencentmusic.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,report.tencentmusic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 442. semantic-overlap / host-inside-host-suffix
- left: `HOST,report.tv.kohesport.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,report.tv.kohesport.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 443. semantic-overlap / host-inside-host-suffix
- left: `HOST,resolve.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,resolve.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 444. semantic-overlap / host-inside-host-suffix
- left: `HOST,review.gdtimg.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,gdtimg.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,review.gdtimg.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 445. semantic-overlap / host-inside-host-suffix
- left: `HOST,rpt.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,rpt.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 446. semantic-overlap / host-inside-host-suffix
- left: `HOST,safebrowsing.urlsec.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,safebrowsing.urlsec.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 447. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdk.e.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,sdk.e.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 448. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdkapp.uve.weibo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST,sdkapp.uve.weibo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 449. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdkconfig.ad.intl.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,sdkconfig.ad.intl.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 450. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdkconfig.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,sdkconfig.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 451. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdkconfig.video.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,sdkconfig.video.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 452. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdkreport.e.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,sdkreport.e.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 453. semantic-overlap / host-inside-host-suffix
- left: `HOST,shouji.sogou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sogou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,shouji.sogou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 454. semantic-overlap / host-inside-host-suffix
- left: `HOST,skdisplay.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,skdisplay.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 455. semantic-overlap / host-inside-host-suffix
- left: `HOST,sngmta.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,sngmta.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 456. semantic-overlap / host-inside-host-suffix
- left: `HOST,snowflake.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,snowflake.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 457. semantic-overlap / host-inside-host-suffix
- left: `HOST,staging-notify.sec.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,staging-notify.sec.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 458. semantic-overlap / host-inside-host-suffix
- left: `HOST,stat.y.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,stat.y.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 459. semantic-overlap / host-inside-host-suffix
- left: `HOST,syh.zybang.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,zybang.com -> direct (blackmatrix-china-services-baidu)`
- decision: `ordered-overlap` -> `HOST,syh.zybang.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 460. semantic-overlap / host-inside-host-suffix
- left: `HOST,t-dsp.pinduoduo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,pinduoduo.com -> direct (blackmatrix-china-services-pinduoduo)`
- decision: `ordered-overlap` -> `HOST,t-dsp.pinduoduo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 461. semantic-overlap / host-inside-host-suffix
- left: `HOST,t.l.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,t.l.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 462. semantic-overlap / host-inside-host-suffix
- left: `HOST,t.track.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,t.track.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 463. semantic-overlap / host-inside-host-suffix
- left: `HOST,t1.a.market.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,t1.a.market.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 464. semantic-overlap / host-inside-host-suffix
- left: `HOST,t2.a.market.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,t2.a.market.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 465. semantic-overlap / host-inside-host-suffix
- left: `HOST,t3.a.market.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,t3.a.market.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 466. semantic-overlap / host-inside-host-suffix
- left: `HOST,tangram.e.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tangram.e.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 467. semantic-overlap / host-inside-host-suffix
- left: `HOST,tdc.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tdc.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 468. semantic-overlap / host-inside-host-suffix
- left: `HOST,test.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,test.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 469. semantic-overlap / host-inside-host-suffix
- left: `HOST,test.e.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,test.e.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 470. semantic-overlap / host-inside-host-suffix
- left: `HOST,tj.b.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tj.b.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 471. semantic-overlap / host-inside-host-suffix
- left: `HOST,tj.video.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tj.video.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 472. semantic-overlap / host-inside-host-suffix
- left: `HOST,tmeadcomm.y.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tmeadcomm.y.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 473. semantic-overlap / host-inside-host-suffix
- left: `HOST,tmfmazu-wangka.m.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tmfmazu-wangka.m.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 474. semantic-overlap / host-inside-host-suffix
- left: `HOST,tmfmazu.m.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tmfmazu.m.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 475. semantic-overlap / host-inside-host-suffix
- left: `HOST,tmfsdk.m.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tmfsdk.m.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 476. semantic-overlap / host-inside-host-suffix
- left: `HOST,tmfsdktcpv4.m.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,tmfsdktcpv4.m.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 477. semantic-overlap / host-inside-host-suffix
- left: `HOST,trace.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,trace.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 478. semantic-overlap / host-inside-host-suffix
- left: `HOST,track.lc.quark.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,quark.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,track.lc.quark.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 479. semantic-overlap / host-inside-host-suffix
- left: `HOST,track.uc.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,uc.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,track.uc.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 480. semantic-overlap / host-inside-host-suffix
- left: `HOST,tracker.ai.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,tracker.ai.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 481. semantic-overlap / host-inside-host-suffix
- left: `HOST,tracking.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,tracking.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 482. semantic-overlap / host-inside-host-suffix
- left: `HOST,tracking.rus.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,tracking.rus.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 483. semantic-overlap / host-inside-host-suffix
- left: `HOST,tz.sec.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,tz.sec.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 484. semantic-overlap / host-inside-host-suffix
- left: `HOST,uedas.qidian.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qidian.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,uedas.qidian.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 485. semantic-overlap / host-inside-host-suffix
- left: `HOST,ulogs.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ulogs.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 486. semantic-overlap / host-inside-host-suffix
- left: `HOST,ulogs.umengcloud.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umengcloud.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ulogs.umengcloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 487. semantic-overlap / host-inside-host-suffix
- left: `HOST,umengacs.m.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,umengacs.m.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 488. semantic-overlap / host-inside-host-suffix
- left: `HOST,umengjmacs.m.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,umengjmacs.m.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 489. semantic-overlap / host-inside-host-suffix
- left: `HOST,umini.shujupie.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,shujupie.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,umini.shujupie.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 490. semantic-overlap / host-inside-host-suffix
- left: `HOST,union-record.oss-cn-zhangjiakou.aliyuncs.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,union-record.oss-cn-zhangjiakou.aliyuncs.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 491. semantic-overlap / host-inside-host-suffix
- left: `HOST,update.avlyun.sec.miui.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,update.avlyun.sec.miui.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 492. semantic-overlap / host-inside-host-suffix
- left: `HOST,uranus.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,uranus.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 493. semantic-overlap / host-inside-host-suffix
- left: `HOST,us.l.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,us.l.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 494. semantic-overlap / host-inside-host-suffix
- left: `HOST,utoken.umeng.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,umeng.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,utoken.umeng.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 495. semantic-overlap / host-inside-host-suffix
- left: `HOST,v2.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,v2.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 496. semantic-overlap / host-inside-host-suffix
- left: `HOST,v2mi.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,v2mi.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 497. semantic-overlap / host-inside-host-suffix
- left: `HOST,v3.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,v3.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 498. semantic-overlap / host-inside-host-suffix
- left: `HOST,vd6.l.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,vd6.l.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 499. semantic-overlap / host-inside-host-suffix
- left: `HOST,video-ad.sm.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sm.cn -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,video-ad.sm.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 500. semantic-overlap / host-inside-host-suffix
- left: `HOST,video-dsp.pddpic.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,pddpic.com -> direct (blackmatrix-china-services-pinduoduo)`
- decision: `ordered-overlap` -> `HOST,video-dsp.pddpic.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 501. semantic-overlap / host-inside-host-suffix
- left: `HOST,video.dispatch.tc.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,video.dispatch.tc.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 502. semantic-overlap / host-inside-host-suffix
- left: `HOST,video.market.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,video.market.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 503. semantic-overlap / host-inside-host-suffix
- left: `HOST,vlive.qqvideo.tc.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,vlive.qqvideo.tc.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 504. semantic-overlap / host-inside-host-suffix
- left: `HOST,w.l.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,w.l.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 505. semantic-overlap / host-inside-host-suffix
- left: `HOST,wcp.taobao.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,taobao.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,wcp.taobao.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 506. semantic-overlap / host-inside-host-suffix
- left: `HOST,win.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,win.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 507. semantic-overlap / host-inside-host-suffix
- left: `HOST,wn.x.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,wn.x.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 508. semantic-overlap / host-inside-host-suffix
- left: `HOST,ws-keyboard.shouji.sogou.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,sogou.com -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,ws-keyboard.shouji.sogou.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 509. semantic-overlap / host-inside-host-suffix
- left: `HOST,ws.sj.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,ws.sj.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 510. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxa.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxa.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 511. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxaintpcos.wxqcloud.qq.com.cn -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com.cn -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxaintpcos.wxqcloud.qq.com.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 512. semantic-overlap / host-inside-host-suffix
- left: `HOST,wximg.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wximg.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 513. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsmw.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxsmw.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 514. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsnsad.tc.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxsnsad.tc.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 515. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsnsdy.tc.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxsnsdy.tc.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 516. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsnsdy.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxsnsdy.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 517. semantic-overlap / host-inside-host-suffix
- left: `HOST,wxsnsdythumb.wxs.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,wxsnsdythumb.wxs.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 518. semantic-overlap / host-inside-host-suffix
- left: `HOST,xc.gdt.qq.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST,xc.gdt.qq.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 519. semantic-overlap / host-inside-host-suffix
- left: `HOST,xlog.jd.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,jd.com -> direct (blackmatrix-china-services-jingdong)`
- decision: `ordered-overlap` -> `HOST,xlog.jd.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 520. semantic-overlap / host-inside-host-suffix
- left: `HOST,yk-ssp.ad.youku.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,yk-ssp.ad.youku.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 521. semantic-overlap / host-inside-host-suffix
- left: `HOST,ykad-gateway.youku.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,ykad-gateway.youku.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 522. semantic-overlap / host-inside-host-suffix
- left: `HOST,yumao.puata.info -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,puata.info -> direct (restore-direct-china-services)`
- decision: `ordered-overlap` -> `HOST,yumao.puata.info -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 523. semantic-overlap / host-inside-host-suffix
- left: `HOST,zeus.ad.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,zeus.ad.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 524. semantic-overlap / host-inside-host-suffix
- left: `HOST,zhihu-web-analytics.zhihu.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,zhihu.com -> direct (blackmatrix-china-services-zhihu)`
- decision: `ordered-overlap` -> `HOST,zhihu-web-analytics.zhihu.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 525. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,a.market.xiaomi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,xiaomi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,a.market.xiaomi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 526. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ad.youku.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ad.youku.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 527. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,adchina.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,afp.adchina.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,adchina.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 528. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,alitui.weibo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,weibo.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,alitui.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 529. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,atm.youku.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,youku.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,atm.youku.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 530. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- right: `HOST-SUFFIX,cpro.baidu.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cpro.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 531. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,baidu.com -> direct (blackmatrix-china-services-baidu)`
- right: `HOST-SUFFIX,pos.baidu.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,pos.baidu.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 532. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,beacon.sina.com.cn -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,sina.com.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,beacon.sina.com.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 533. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,e.qq.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,e.qq.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 534. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gdt.qq.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gdt.qq.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 535. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,l.qq.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,qq.com -> direct (blackmatrix-china-services-tencent)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,l.qq.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 536. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST-SUFFIX,alitui.weibo.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,alitui.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 537. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,adimg.uve.weibo.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,adimg.uve.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 538. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,adimg.vue.weibo.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,adimg.vue.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 539. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,adstrategy.biz.weibo.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,adstrategy.biz.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 540. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,bootpreload.uve.weibo.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,bootpreload.uve.weibo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 541. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,biz.weibo.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,biz.weibo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 542. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,datacollection.uve.weibo.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,datacollection.uve.weibo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 543. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,gw5.push.mcp.weibo.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,gw5.push.mcp.weibo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 544. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,gw6.push.mcp.weibo.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,gw6.push.mcp.weibo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 545. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,huodong.weibo.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,huodong.weibo.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 546. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,weibo -> direct (blackmatrix-china-services-sina)`
- right: `HOST,sdkapp.uve.weibo.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,sdkapp.uve.weibo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ china-streaming

### 547. semantic-overlap / host-inside-host-suffix
- left: `HOST,t7z.cupid.iqiyi.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,t7z.cupid.iqiyi.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 548. semantic-overlap / host-inside-host-suffix
- left: `HOST,t7z.cupid.ptqy.gitv.tv -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,gitv.tv -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,t7z.cupid.ptqy.gitv.tv -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 549. semantic-overlap / host-inside-host-suffix
- left: `HOST,alicoccdncnc-xn.inter.71edge.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,71edge.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,alicoccdncnc-xn.inter.71edge.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 550. semantic-overlap / host-inside-host-suffix
- left: `HOST,alicoccdnct-xn.inter.71edge.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,71edge.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,alicoccdnct-xn.inter.71edge.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 551. semantic-overlap / host-inside-host-suffix
- left: `HOST,bdcdncnc.inter.71edge.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,71edge.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,bdcdncnc.inter.71edge.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 552. semantic-overlap / host-inside-host-suffix
- left: `HOST,ifacelog.iqiyi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,ifacelog.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 553. semantic-overlap / host-inside-host-suffix
- left: `HOST,liveats-vod.video.ptqy.gitv.tv -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,gitv.tv -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,liveats-vod.video.ptqy.gitv.tv -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 554. semantic-overlap / host-inside-host-suffix
- left: `HOST,mbdlog.iqiyi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,mbdlog.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 555. semantic-overlap / host-inside-host-suffix
- left: `HOST,policy.video.ptqy.gitv.tv -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,gitv.tv -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,policy.video.ptqy.gitv.tv -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 556. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdk-cache.video.ptqy.gitv.tv -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,gitv.tv -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,sdk-cache.video.ptqy.gitv.tv -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 557. semantic-overlap / host-inside-host-suffix
- left: `HOST,static-s.iqiyi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,static-s.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 558. semantic-overlap / host-inside-host-suffix
- left: `HOST,tpa-hcdn.iqiyi.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,tpa-hcdn.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 559. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,t7z.cupid.iqiyi.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,t7z.cupid.iqiyi.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 560. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,ifacelog.iqiyi.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,ifacelog.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 561. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,mbdlog.iqiyi.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,mbdlog.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 562. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,static-s.iqiyi.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,static-s.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 563. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,tpa-hcdn.iqiyi.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,tpa-hcdn.iqiyi.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 564. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,101.227.97.240/32 -> reject (rulego-advertising)`
- right: `IP-CIDR,101.224.0.0/13 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,101.227.97.240/32 -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 565. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,101.227.200.11/32 -> reject (rulego-advertising)`
- right: `IP-CIDR,101.224.0.0/13 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,101.227.200.11/32 -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 566. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,101.227.200.28/32 -> reject (rulego-advertising)`
- right: `IP-CIDR,101.224.0.0/13 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,101.227.200.28/32 -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ china-direct

### 567. exact-policy / same-rule-different-policy
- left: `HOST,ad.12306.cn -> reject (rulego-advertising)`
- right: `HOST,ad.12306.cn -> direct (blackmatrix-direct)`
- decision: `prefer-reject` -> `HOST,ad.12306.cn -> reject (rulego-advertising)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 568. exact-policy / same-rule-different-policy
- left: `HOST,errlog.umeng.com -> reject (awavenue-ads)`
- right: `HOST,errlog.umeng.com -> direct (blackmatrix-direct)`
- decision: `prefer-reject` -> `HOST,errlog.umeng.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 569. exact-policy / same-rule-different-policy
- left: `HOST,tracking.miui.com -> reject (awavenue-ads)`
- right: `HOST,tracking.miui.com -> direct (blackmatrix-direct)`
- decision: `prefer-reject` -> `HOST,tracking.miui.com -> reject (awavenue-ads)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 570. semantic-overlap / host-inside-host-suffix
- left: `HOST,adsp.xunlei.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,xunlei.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,adsp.xunlei.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 571. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-analytics-events.apple.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,weather-analytics-events.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,weather-analytics-events.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 572. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,adservice -> reject (rulego-advertising)`
- right: `HOST-KEYWORD,api-adservices.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,adservice -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 573. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,api-adservices.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,api-adservices.apple.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,api-adservices.apple.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 574. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,grs.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,grs.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 575. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,logbak.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,logbak.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 576. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,logservice.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,logservice.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 577. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,logservice1.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,logservice1.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 578. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,metrics.data.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,metrics.data.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 579. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,metrics.icloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,metrics.icloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 580. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,metrics2.data.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,metrics2.data.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 581. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,data.hicloud.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,data.hicloud.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 582. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,trip.com -> direct (blackmatrix-direct)`
- right: `HOST,ma-adx.ctrip.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,ma-adx.ctrip.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## reject ↔ proxy

### 583. semantic-overlap / host-inside-host-suffix
- left: `HOST,mobileads.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,mobileads.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 584. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.viber.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,viber.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads.viber.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 585. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads-d.viber.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,viber.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads-d.viber.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 586. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.aws.viber.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,viber.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads.aws.viber.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 587. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.auctions.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads.auctions.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 588. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.finance.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads.finance.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 589. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 590. semantic-overlap / host-inside-host-suffix
- left: `HOST,ads.linkedin.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,linkedin.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,ads.linkedin.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 591. semantic-overlap / host-inside-host-suffix
- left: `HOST,analytics.pointdrive.linkedin.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,linkedin.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,analytics.pointdrive.linkedin.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 592. semantic-overlap / host-inside-host-suffix
- left: `HOST,analytics.query.yahoo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,analytics.query.yahoo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 593. semantic-overlap / host-inside-host-suffix
- left: `HOST,browser.events.data.msn.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,browser.events.data.msn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 594. semantic-overlap / host-inside-host-suffix
- left: `HOST,gemini.yahoo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,gemini.yahoo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 595. semantic-overlap / host-inside-host-suffix
- left: `HOST,geo.yahoo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,geo.yahoo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 596. semantic-overlap / host-inside-host-suffix
- left: `HOST,log.fc.yahoo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,log.fc.yahoo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 597. semantic-overlap / host-inside-host-suffix
- left: `HOST,metrika.yandex.ru -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yandex.ru -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,metrika.yandex.ru -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 598. semantic-overlap / host-inside-host-suffix
- left: `HOST,udc.yahoo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,udc.yahoo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 599. semantic-overlap / host-inside-host-suffix
- left: `HOST,udcm.yahoo.com -> reject (awavenue-ads)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,udcm.yahoo.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 600. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 601. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads1.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads1.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 602. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads2.msn.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads2.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 603. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,adserver.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,adserver.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 604. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,adspecs.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,adspecs.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 605. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,advertising.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,advertising.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 606. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gemini.yahoo.com -> reject (rulego-advertising)`
- right: `HOST-SUFFIX,yahoo.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.yahoo.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 607. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,rads.msn.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,rads.msn.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 608. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadservices.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 609. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleadsserving.cn -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadsserving.cn -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 610. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesyndication.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 611. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagservices.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 612. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,ads.google.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,ads.google.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 613. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,adsense.google.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,adsense.google.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 614. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,adservice.google.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,adservice.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 615. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,afs.googlesyndication.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,afs.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 616. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,click.googleanalytics.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,click.googleanalytics.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 617. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,crashlyticsreports-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 618. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,firebaselogging-pa.googleapis.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 619. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,google-analytics.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,google-analytics.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 620. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleads.g.doubleclick-cn.net -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleads.g.doubleclick-cn.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 621. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleads.g.doubleclick.net -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleads.g.doubleclick.net -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 622. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleadservices-cn.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleadservices-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 623. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleadservices.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googleadservices.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 624. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googletagservices-cn.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,googletagservices-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 625. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,lh3.googleadsserving.cn -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,lh3.googleadsserving.cn -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 626. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,ogads-pa.clients6.google.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,ogads-pa.clients6.google.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 627. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,pagead2.googleadservices.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,pagead2.googleadservices.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 628. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,pagead2.googlesyndication.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,pagead2.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 629. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,tpc.googlesyndication-cn.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,tpc.googlesyndication-cn.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 630. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,tpc.googlesyndication.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,tpc.googlesyndication.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 631. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,.facebook -> 全球加速 (rulego-proxy)`
- right: `HOST,an.facebook.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,an.facebook.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 632. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,.pinterest -> 全球加速 (rulego-proxy)`
- right: `HOST,ads.pinterest.com -> reject (rulego-advertising)`
- decision: `ordered-overlap` -> `HOST,ads.pinterest.com -> reject (rulego-advertising)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 633. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,.pinterest -> 全球加速 (rulego-proxy)`
- right: `HOST,analytics.pinterest.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,analytics.pinterest.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 634. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,.pinterest -> 全球加速 (rulego-proxy)`
- right: `HOST,log.pinterest.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,log.pinterest.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 635. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,.pinterest -> 全球加速 (rulego-proxy)`
- right: `HOST,widgets.pinterest.com -> reject (awavenue-ads)`
- decision: `ordered-overlap` -> `HOST,widgets.pinterest.com -> reject (awavenue-ads)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ social

### 636. semantic-overlap / host-inside-host-suffix
- left: `HOST,track.tiara.daum.net -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,daum.net -> 全球加速 (blackmatrix-social-kakaotalk)`
- decision: `ordered-overlap` -> `HOST,track.tiara.daum.net -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 637. semantic-overlap / host-inside-host-suffix
- left: `HOST,track.tiara.kakao.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,kakao.com -> 全球加速 (blackmatrix-social-kakaotalk)`
- decision: `ordered-overlap` -> `HOST,track.tiara.kakao.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ google

### 638. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,google-analytics.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-reject` -> `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)` (Reject rules take precedence over ordinary direct or proxy rules.)

### 639. semantic-overlap / host-inside-host-suffix
- left: `HOST,google-analytics.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 640. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ microsoft

### 641. semantic-overlap / host-inside-host-suffix
- left: `HOST,c.bing.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,bing.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,c.bing.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 642. semantic-overlap / host-inside-host-suffix
- left: `HOST,c.clarity.ms -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,clarity.ms -> 微软服务 (restore-published-microsoft)`
- decision: `ordered-overlap` -> `HOST,c.clarity.ms -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 643. semantic-overlap / host-inside-host-suffix
- left: `HOST,o.clarity.ms -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,clarity.ms -> 微软服务 (restore-published-microsoft)`
- decision: `ordered-overlap` -> `HOST,o.clarity.ms -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 644. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.clarity.ms -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,clarity.ms -> 微软服务 (restore-published-microsoft)`
- decision: `ordered-overlap` -> `HOST,www.clarity.ms -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ global-media

### 645. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,bam.nr-data.net -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,nr-data.net -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,nr-data.net -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ china-services

### 646. semantic-overlap / host-inside-host-suffix
- left: `HOST,flash.sec.miui.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,flash.sec.miui.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 647. semantic-overlap / host-inside-host-suffix
- left: `HOST,tracking.intl.miui.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,tracking.intl.miui.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 648. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,miui.com -> direct (blackmatrix-china-services-xiaomi)`
- right: `HOST-SUFFIX,tracking.miui.com -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tracking.miui.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ china-direct

### 649. semantic-overlap / host-inside-host-suffix
- left: `HOST,tracking.miui.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,tracking.miui.com -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tracking.miui.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## privacy ↔ proxy

### 650. semantic-overlap / host-inside-host-suffix
- left: `HOST,c.bing.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,bing.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,c.bing.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 651. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads.linkedin.com -> reject (rulego-tracking)`
- right: `HOST-SUFFIX,linkedin.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads.linkedin.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

### 652. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-analytics.com -> reject (rulego-tracking)` (Both rules are retained. Reject rules take precedence over ordinary direct or proxy rules.)

## ai ↔ developer

### 653. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,grazie.ai -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,grazie.ai -> 全球加速 (blackmatrix-developer-jetbrains)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,grazie.ai -> 全球加速 (blackmatrix-developer-jetbrains)` (An explicit value-category override applies to this exact conflict.)

### 654. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,jetbrains.ai -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,jetbrains.ai -> 全球加速 (blackmatrix-developer-jetbrains)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,jetbrains.ai -> 全球加速 (blackmatrix-developer-jetbrains)` (An explicit value-category override applies to this exact conflict.)

### 655. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,grazie.aws.intellij.net -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,intellij.net -> 全球加速 (blackmatrix-developer-jetbrains)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,grazie.aws.intellij.net -> AI (acl4ssr-ai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## ai ↔ github

### 656. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,githubcopilot.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,githubcopilot.com -> GitHub (blackmatrix-github)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,githubcopilot.com -> AI (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 657. exact-policy / same-rule-different-policy
- left: `HOST,copilot-telemetry-service.githubusercontent.com -> AI (metacubex-ai)`
- right: `HOST,copilot-telemetry-service.githubusercontent.com -> GitHub (metacubex-github)`
- decision: `prefer-value-category` -> `HOST,copilot-telemetry-service.githubusercontent.com -> GitHub (metacubex-github)` (An explicit value-category override applies to this exact conflict.)

### 658. exact-policy / same-rule-different-policy
- left: `HOST,copilot-telemetry.githubusercontent.com -> AI (metacubex-ai)`
- right: `HOST,copilot-telemetry.githubusercontent.com -> GitHub (metacubex-github)`
- decision: `prefer-value-category` -> `HOST,copilot-telemetry.githubusercontent.com -> GitHub (metacubex-github)` (An explicit value-category override applies to this exact conflict.)

### 659. exact-policy / same-rule-different-policy
- left: `HOST,production-copilot-host-westus.webpubsub.azure.com -> AI (metacubex-ai)`
- right: `HOST,production-copilot-host-westus.webpubsub.azure.com -> GitHub (metacubex-github)`
- decision: `prefer-value-category` -> `HOST,production-copilot-host-westus.webpubsub.azure.com -> AI (metacubex-ai)` (An explicit value-category override applies to this exact conflict.)

### 660. exact-policy / same-rule-different-policy
- left: `HOST,copilot-workspace.githubnext.com -> AI (metacubex-ai)`
- right: `HOST,copilot-workspace.githubnext.com -> GitHub (restore-published-github)`
- decision: `prefer-value-category` -> `HOST,copilot-workspace.githubnext.com -> GitHub (restore-published-github)` (An explicit value-category override applies to this exact conflict.)

### 661. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.githubcopilot.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,githubcopilot.com -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST,api.githubcopilot.com -> AI (acl4ssr-ai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 662. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-proxy.githubusercontent.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST,copilot-proxy.githubusercontent.com -> AI (acl4ssr-ai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 663. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-telemetry-service.githubusercontent.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 664. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-telemetry.githubusercontent.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 665. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-workspace.githubnext.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,githubnext.com -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,githubnext.com -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 666. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,githubcopilot.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,githubcopilot.com -> AI (rulego-ai-supplement)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 667. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST,api.githubcopilot.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,api.githubcopilot.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 668. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST,copilot-proxy.githubusercontent.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,copilot-proxy.githubusercontent.com -> AI (acl4ssr-ai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 669. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST,copilot-telemetry-service.githubusercontent.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 670. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST,copilot-telemetry.githubusercontent.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 671. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST,copilot-workspace.githubnext.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## ai ↔ apple

### 672. exact-policy / same-rule-different-policy
- left: `HOST,gspe1-ssl.ls.apple.com -> AI (rulego-ai-supplement)`
- right: `HOST,gspe1-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-value-category` -> `HOST,gspe1-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 673. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.cloudflare.com -> AI (rulego-ai-supplement)`
- right: `HOST,apple-relay.cloudflare.com -> 苹果服务 (custom-apple)`
- decision: `prefer-value-category` -> `HOST,apple-relay.cloudflare.com -> 苹果服务 (custom-apple)` (An explicit value-category override applies to this exact conflict.)

### 674. exact-policy / same-rule-different-policy
- left: `HOST,cp4.cloudflare.com -> AI (rulego-ai-supplement)`
- right: `HOST,cp4.cloudflare.com -> 苹果服务 (custom-apple)`
- decision: `prefer-value-category` -> `HOST,cp4.cloudflare.com -> 苹果服务 (custom-apple)` (An explicit value-category override applies to this exact conflict.)

### 675. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.fastly-edge.com -> AI (rulego-ai-supplement)`
- right: `HOST,apple-relay.fastly-edge.com -> 苹果服务 (restore-published-apple)`
- decision: `prefer-value-category` -> `HOST,apple-relay.fastly-edge.com -> 苹果服务 (restore-published-apple)` (An explicit value-category override applies to this exact conflict.)

### 676. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe1-ssl.ls.apple.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## ai ↔ social

### 677. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,grok.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,grok.com -> 全球加速 (blackmatrix-social-twitter)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,grok.com -> AI (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 678. exact-policy / same-rule-different-policy
- left: `HOST,graph.facebook.com -> AI (rulego-ai-supplement)`
- right: `HOST,graph.facebook.com -> 全球加速 (blackmatrix-social-whatsapp)`
- decision: `prefer-value-category` -> `HOST,graph.facebook.com -> 全球加速 (blackmatrix-social-whatsapp)` (An explicit value-category override applies to this exact conflict.)

### 679. semantic-overlap / host-inside-host-suffix
- left: `HOST,graph.facebook.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,facebook.com -> 全球加速 (blackmatrix-social-facebook)`
- decision: `ordered-overlap` -> `HOST,graph.facebook.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 680. semantic-overlap / host-inside-host-suffix
- left: `HOST,imagine.meta.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,meta.com -> 全球加速 (blackmatrix-social-facebook)`
- decision: `ordered-overlap` -> `HOST,imagine.meta.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 681. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ai.meta.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,meta.com -> 全球加速 (blackmatrix-social-facebook)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ai.meta.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 682. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aidemos.meta.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,meta.com -> 全球加速 (blackmatrix-social-facebook)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aidemos.meta.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 683. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,grok.x.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,x.com -> 全球加速 (blackmatrix-social-twitter)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,grok.x.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 684. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,facebook -> 全球加速 (blackmatrix-social-facebook)`
- right: `HOST,graph.facebook.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,graph.facebook.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## ai ↔ google

### 685. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,deepmind.com -> AI (blackmatrix-gemini)`
- right: `HOST-SUFFIX,deepmind.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST-SUFFIX,deepmind.com -> AI (blackmatrix-gemini)` (The configured business-category priority applies to this exact conflict.)

### 686. semantic-overlap / host-inside-host-suffix
- left: `HOST,ai.google.dev -> AI (blackmatrix-gemini)`
- right: `HOST-SUFFIX,google.dev -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,ai.google.dev -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 687. semantic-overlap / host-inside-host-suffix
- left: `HOST,alkalimakersuite-pa.clients6.google.com -> AI (blackmatrix-gemini)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuite-pa.clients6.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 688. semantic-overlap / host-inside-host-suffix
- left: `HOST,makersuite.google.com -> AI (blackmatrix-gemini)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,makersuite.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 689. semantic-overlap / host-inside-host-suffix
- left: `HOST,aistudio.google.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,aistudio.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 690. semantic-overlap / host-inside-host-suffix
- left: `HOST,alkalicore-pa.clients6.google.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alkalicore-pa.clients6.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 691. semantic-overlap / host-inside-host-suffix
- left: `HOST,bard.google.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,bard.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 692. semantic-overlap / host-inside-host-suffix
- left: `HOST,gemini.google.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,gemini.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 693. semantic-overlap / host-inside-host-suffix
- left: `HOST,robinfrontend-pa.googleapis.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,robinfrontend-pa.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 694. semantic-overlap / host-inside-host-suffix
- left: `HOST,geminiweb-pa.clients.google.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,geminiweb-pa.clients.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 695. semantic-overlap / host-inside-host-suffix
- left: `HOST,geminiweb-pa.clients6.google.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,geminiweb-pa.clients6.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 696. semantic-overlap / host-inside-host-suffix
- left: `HOST,generativelanguage.googleapis.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,generativelanguage.googleapis.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 697. semantic-overlap / host-inside-host-suffix
- left: `HOST,notebooklm-pa.googleapis.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,notebooklm-pa.googleapis.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 698. semantic-overlap / host-inside-host-suffix
- left: `HOST,notebooklm.google.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,notebooklm.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 699. semantic-overlap / host-inside-host-suffix
- left: `HOST,aicode.clients.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,aicode.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 700. semantic-overlap / host-inside-host-suffix
- left: `HOST,aicode.clients6.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,aicode.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 701. semantic-overlap / host-inside-host-suffix
- left: `HOST,aicode.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,aicode.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 702. semantic-overlap / host-inside-host-suffix
- left: `HOST,aida.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,aida.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 703. semantic-overlap / host-inside-host-suffix
- left: `HOST,aisandbox-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,aisandbox-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 704. semantic-overlap / host-inside-host-suffix
- left: `HOST,alkalicore-pa.clients.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alkalicore-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 705. semantic-overlap / host-inside-host-suffix
- left: `HOST,alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 706. semantic-overlap / host-inside-host-suffix
- left: `HOST,alkalimakersuiteapplets.pa.clients.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuiteapplets.pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 707. semantic-overlap / host-inside-host-suffix
- left: `HOST,alkalimakersuiteapplets.pa.clients6.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuiteapplets.pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 708. semantic-overlap / host-inside-host-suffix
- left: `HOST,antigravity-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,antigravity-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 709. semantic-overlap / host-inside-host-suffix
- left: `HOST,antigravity.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,antigravity.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 710. semantic-overlap / host-inside-host-suffix
- left: `HOST,appsgenaiserver-pa.clients.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 711. semantic-overlap / host-inside-host-suffix
- left: `HOST,appsgenaiserver-pa.clients6.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 712. semantic-overlap / host-inside-host-suffix
- left: `HOST,appsgenaiserver-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 713. semantic-overlap / host-inside-host-suffix
- left: `HOST,cloudaicompanion.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,cloudaicompanion.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 714. semantic-overlap / host-inside-host-suffix
- left: `HOST,cloudcode-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,cloudcode-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 715. semantic-overlap / host-inside-host-suffix
- left: `HOST,daily-cloudcode-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,daily-cloudcode-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 716. semantic-overlap / host-inside-host-suffix
- left: `HOST,geller-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,geller-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 717. semantic-overlap / host-inside-host-suffix
- left: `HOST,labstailwind.pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,labstailwind.pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 718. semantic-overlap / host-inside-host-suffix
- left: `HOST,notebooklm.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,notebooklm.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 719. semantic-overlap / host-inside-host-suffix
- left: `HOST,proactivebackend-pa.googleapis.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,proactivebackend-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 720. semantic-overlap / host-inside-host-suffix
- left: `HOST,webchannel-alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,webchannel-alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 721. semantic-overlap / host-inside-host-suffix
- left: `HOST,webchannel-alkalimakersuite-pa.clients6.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,webchannel-alkalimakersuite-pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 722. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ai.google.dev -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.dev -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ai.google.dev -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 723. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aicode.googleapis.com -> AI (restore-published-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aicode.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 724. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aida.googleapis.com -> AI (restore-published-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aida.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 725. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aisandbox-pa.googleapis.com -> AI (restore-published-ai)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aisandbox-pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 726. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aistudio.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aistudio.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 727. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,antigravity.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,antigravity.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 728. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,bard.google.com -> AI (blackmatrix-gemini)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bard.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 729. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,flow.google.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,flow.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 730. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,geller-pa.googleapis.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,geller-pa.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 731. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gemini.google.com -> AI (blackmatrix-gemini)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 732. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gemini.gstatic.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,gstatic.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.gstatic.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 733. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,generativelanguage.googleapis.com -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,generativelanguage.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 734. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,jules.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,jules.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 735. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,labs.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labs.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 736. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,makersuite.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,makersuite.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 737. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,notebook.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebook.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 738. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,notebooklm.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebooklm.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 739. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,opal.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,opal.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 740. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,labstailwind.pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labstailwind.pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 741. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,proactivebackend-pa.googleapis.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,proactivebackend-pa.googleapis.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 742. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,robinfrontend-pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,robinfrontend-pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 743. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,stitch.withgoogle.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,withgoogle.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,stitch.withgoogle.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 744. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,notebooklm.google -> AI (rulego-ai-supplement)`
- right: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,notebooklm.google -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 745. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,labs.google -> AI (rulego-ai-supplement)`
- right: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,labs.google -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 746. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,ai.google.dev -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST,ai.google.dev -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 747. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alkalimakersuite-pa.clients6.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuite-pa.clients6.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 748. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,makersuite.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST,makersuite.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 749. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,bard.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bard.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 750. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,deepmind.google -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,deepmind.google -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 751. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gemini.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 752. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,generativeai.google -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,generativeai.google -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 753. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,proactivebackend-pa.googleapis.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,proactivebackend-pa.googleapis.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 754. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,makersuite.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,makersuite.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 755. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,aistudio.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,aistudio.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 756. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alkalicore-pa.clients6.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,alkalicore-pa.clients6.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 757. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,antigravity.google -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,antigravity.google -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 758. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,geller-pa.googleapis.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,geller-pa.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 759. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,generativelanguage.googleapis.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,generativelanguage.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 760. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,bard.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,bard.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 761. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,gemini.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,gemini.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 762. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,robinfrontend-pa.googleapis.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,robinfrontend-pa.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 763. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,geminiweb-pa.clients.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,geminiweb-pa.clients.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 764. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,geminiweb-pa.clients6.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,geminiweb-pa.clients6.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 765. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,generativelanguage.googleapis.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,generativelanguage.googleapis.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 766. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,notebooklm-pa.googleapis.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,notebooklm-pa.googleapis.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 767. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,notebooklm.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,notebooklm.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 768. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,notebooklm.google -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebooklm.google -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 769. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,notebooklm.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebooklm.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 770. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,ai.google.dev -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ai.google.dev -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 771. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,aistudio.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aistudio.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 772. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,antigravity.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,antigravity.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 773. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,antigravity.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,antigravity.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 774. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,flow.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,flow.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 775. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,flow.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,flow.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 776. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gemini.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 777. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,jules.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,jules.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 778. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,jules.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,jules.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 779. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,labs.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labs.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 780. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,labs.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labs.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 781. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,notebook.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebook.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 782. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,notebook.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebook.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 783. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,opal.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,opal.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 784. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,opal.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,opal.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 785. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,stitch.withgoogle.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,stitch.withgoogle.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 786. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,aicode.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aicode.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 787. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,aicode.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aicode.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 788. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,aicode.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aicode.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 789. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,aida.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aida.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 790. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,aisandbox-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aisandbox-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 791. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alkalicore-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalicore-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 792. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 793. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alkalimakersuiteapplets.pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuiteapplets.pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 794. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alkalimakersuiteapplets.pa.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuiteapplets.pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 795. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,antigravity-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,antigravity-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 796. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,antigravity.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,antigravity.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 797. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,appsgenaiserver-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 798. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,appsgenaiserver-pa.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 799. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,appsgenaiserver-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 800. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,cloudaicompanion.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,cloudaicompanion.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 801. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,cloudcode-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,cloudcode-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 802. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,daily-cloudcode-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,daily-cloudcode-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 803. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,geller-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,geller-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 804. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,labstailwind.pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,labstailwind.pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 805. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,notebooklm.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,notebooklm.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 806. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,proactivebackend-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,proactivebackend-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 807. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,webchannel-alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,webchannel-alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 808. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,webchannel-alkalimakersuite-pa.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,webchannel-alkalimakersuite-pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 809. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,labstailwind.pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labstailwind.pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 810. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,robinfrontend-pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,robinfrontend-pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 811. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,aisandbox-pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aisandbox-pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 812. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,aicode.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aicode.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 813. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,aida.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aida.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## ai ↔ microsoft

### 814. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,copilot-stg.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,copilot-stg.com -> 微软服务 (restore-published-microsoft)`
- decision: `prefer-category` -> `HOST-SUFFIX,copilot-stg.com -> AI (metacubex-ai)` (The configured business-category priority applies to this exact conflict.)

### 815. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,copilot.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,copilot.com -> 微软服务 (restore-published-microsoft)`
- decision: `prefer-category` -> `HOST-SUFFIX,copilot.com -> AI (metacubex-ai)` (The configured business-category priority applies to this exact conflict.)

### 816. semantic-overlap / host-inside-host-suffix
- left: `HOST,openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net -> AI (blackmatrix-openai)`
- right: `HOST-SUFFIX,azurefd.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net -> AI (blackmatrix-openai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 817. semantic-overlap / host-inside-host-suffix
- left: `HOST,openaicomproductionae4b.blob.core.windows.net -> AI (blackmatrix-openai)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,openaicomproductionae4b.blob.core.windows.net -> AI (blackmatrix-openai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 818. semantic-overlap / host-inside-host-suffix
- left: `HOST,production-openaicom-storage.azureedge.net -> AI (blackmatrix-openai)`
- right: `HOST-SUFFIX,azureedge.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,production-openaicom-storage.azureedge.net -> AI (blackmatrix-openai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 819. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot.microsoft.com -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,copilot.microsoft.com -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 820. semantic-overlap / host-inside-host-suffix
- left: `HOST,gateway.bingviz.microsoft.net -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,microsoft.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gateway.bingviz.microsoft.net -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 821. semantic-overlap / host-inside-host-suffix
- left: `HOST,gateway.bingviz.microsoftapp.net -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,microsoftapp.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gateway.bingviz.microsoftapp.net -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 822. semantic-overlap / host-inside-host-suffix
- left: `HOST,sydney.bing.com -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,bing.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,sydney.bing.com -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 823. semantic-overlap / host-inside-host-suffix
- left: `HOST,openaiapi-site.azureedge.net -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,azureedge.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,openaiapi-site.azureedge.net -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 824. semantic-overlap / host-inside-host-suffix
- left: `HOST,openaiassets.blob.core.windows.net -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,openaiassets.blob.core.windows.net -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 825. semantic-overlap / host-inside-host-suffix
- left: `HOST,production-copilot-host-westus.webpubsub.azure.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,azure.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,production-copilot-host-westus.webpubsub.azure.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 826. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ai.azure.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,azure.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ai.azure.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 827. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,api.microsoftapp.net -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,microsoftapp.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,api.microsoftapp.net -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 828. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,azureedge.net -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,openaiapi-site.azureedge.net -> AI (blackmatrix-openai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,openaiapi-site.azureedge.net -> AI (blackmatrix-openai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 829. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,bing-shopping.microsoft-falcon.io -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,microsoft-falcon.io -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bing-shopping.microsoft-falcon.io -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 830. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,bing.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,edgeservices.bing.com -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,edgeservices.bing.com -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 831. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,coderabbit.gallery.vsassets.io -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,vsassets.io -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,coderabbit.gallery.vsassets.io -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 832. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,copilot.cloud.microsoft -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,microsoft -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,copilot.cloud.microsoft -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 833. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,copilot.microsoft.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,copilot.microsoft.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 834. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,copilot.microsoft.com -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST,copilot.microsoft.com -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 835. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,gateway.bingviz.microsoft.net -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST,gateway.bingviz.microsoft.net -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 836. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,gateway.bingviz.microsoftapp.net -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST,gateway.bingviz.microsoftapp.net -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 837. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,api.microsoftapp.net -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,api.microsoftapp.net -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 838. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,bing-shopping.microsoft-falcon.io -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bing-shopping.microsoft-falcon.io -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 839. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,copilot.cloud.microsoft -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,copilot.cloud.microsoft -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 840. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,copilot.microsoft.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,copilot.microsoft.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## ai ↔ china-services

### 841. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,qwen.ai -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,qwen.ai -> direct (blackmatrix-china-services-alibaba)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,qwen.ai -> direct (blackmatrix-china-services-alibaba)` (An explicit value-category override applies to this exact conflict.)

## ai ↔ china-direct

### 842. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe1-ssl.ls.apple.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,gspe1-ssl.ls.apple.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## ai ↔ proxy

### 843. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,civitai.com -> AI (custom-ai)`
- right: `HOST-SUFFIX,civitai.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,civitai.com -> AI (custom-ai)` (The configured business-category priority applies to this exact conflict.)

### 844. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,dify.ai -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,dify.ai -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,dify.ai -> AI (metacubex-ai)` (The configured business-category priority applies to this exact conflict.)

### 845. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,huggingface.co -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,huggingface.co -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,huggingface.co -> AI (metacubex-ai)` (The configured business-category priority applies to this exact conflict.)

### 846. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,perplexity.ai -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,perplexity.ai -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,perplexity.ai -> AI (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 847. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,poe.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,poe.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,poe.com -> AI (metacubex-ai)` (The configured business-category priority applies to this exact conflict.)

### 848. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,meta.ai -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,meta.ai -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,meta.ai -> AI (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 849. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,chatgpt.com -> AI (blackmatrix-openai)`
- right: `HOST-SUFFIX,chatgpt.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,chatgpt.com -> AI (blackmatrix-openai)` (An explicit value-category override applies to this exact conflict.)

### 850. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,openai.com -> AI (blackmatrix-openai)`
- right: `HOST-SUFFIX,openai.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,openai.com -> AI (blackmatrix-openai)` (An explicit value-category override applies to this exact conflict.)

### 851. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,x.ai -> AI (rulego-ai-supplement)`
- right: `HOST-SUFFIX,x.ai -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,x.ai -> AI (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 852. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.cloudflare.com -> AI (rulego-ai-supplement)`
- right: `HOST,apple-relay.cloudflare.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apple-relay.cloudflare.com -> 全球加速 (rulego-proxy)` (An explicit value-category override applies to this exact conflict.)

### 853. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.fastly-edge.com -> AI (rulego-ai-supplement)`
- right: `HOST,apple-relay.fastly-edge.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apple-relay.fastly-edge.com -> 全球加速 (rulego-proxy)` (An explicit value-category override applies to this exact conflict.)

### 854. exact-policy / same-rule-different-policy
- left: `HOST,cp4.cloudflare.com -> AI (rulego-ai-supplement)`
- right: `HOST,cp4.cloudflare.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,cp4.cloudflare.com -> 全球加速 (rulego-proxy)` (An explicit value-category override applies to this exact conflict.)

### 855. exact-policy / same-rule-different-policy
- left: `HOST,copilot.microsoft.com -> AI (blackmatrix-copilot)`
- right: `HOST,copilot.microsoft.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,copilot.microsoft.com -> AI (blackmatrix-copilot)` (An explicit value-category override applies to this exact conflict.)

### 856. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot.microsoft.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,copilot.microsoft.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,copilot.microsoft.com -> AI (acl4ssr-ai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 857. semantic-overlap / host-inside-host-suffix
- left: `HOST,sydney.bing.com -> AI (blackmatrix-copilot)`
- right: `HOST-SUFFIX,bing.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,sydney.bing.com -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 858. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-proxy.githubusercontent.com -> AI (acl4ssr-ai)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,copilot-proxy.githubusercontent.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 859. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-telemetry-service.githubusercontent.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,copilot-telemetry-service.githubusercontent.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 860. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-telemetry.githubusercontent.com -> AI (metacubex-ai)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,copilot-telemetry.githubusercontent.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 861. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,bing.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,edgeservices.bing.com -> AI (blackmatrix-copilot)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,edgeservices.bing.com -> AI (blackmatrix-copilot)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 862. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,openai -> AI (blackmatrix-openai)`
- right: `HOST-SUFFIX,openai.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,openai -> AI (blackmatrix-openai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 863. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,notebooklm.google -> AI (rulego-ai-supplement)`
- right: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,notebooklm.google -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 864. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,labs.google -> AI (rulego-ai-supplement)`
- right: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,labs.google -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 865. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,chatgpt -> AI (restore-published-ai)`
- right: `HOST-SUFFIX,chatgpt.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,chatgpt -> AI (restore-published-ai)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 866. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,ai.google.dev -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST,ai.google.dev -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 867. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alkalimakersuite-pa.clients6.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuite-pa.clients6.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 868. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,makersuite.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST,makersuite.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 869. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,bard.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,bard.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 870. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,deepmind.google -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,deepmind.google -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 871. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,gemini.google.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.google.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 872. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,generativeai.google -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,generativeai.google -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 873. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,proactivebackend-pa.googleapis.com -> AI (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,proactivebackend-pa.googleapis.com -> AI (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 874. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,makersuite.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,makersuite.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 875. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,aistudio.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,aistudio.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 876. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alkalicore-pa.clients6.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,alkalicore-pa.clients6.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 877. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,antigravity.google -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,antigravity.google -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 878. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,geller-pa.googleapis.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,geller-pa.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 879. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,generativelanguage.googleapis.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,generativelanguage.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 880. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,bard.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,bard.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 881. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,gemini.google.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,gemini.google.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 882. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,robinfrontend-pa.googleapis.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,robinfrontend-pa.googleapis.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 883. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,geminiweb-pa.clients.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,geminiweb-pa.clients.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 884. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,geminiweb-pa.clients6.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,geminiweb-pa.clients6.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 885. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,generativelanguage.googleapis.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,generativelanguage.googleapis.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 886. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,notebooklm-pa.googleapis.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,notebooklm-pa.googleapis.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 887. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,notebooklm.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST,notebooklm.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 888. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,notebooklm.google -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebooklm.google -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 889. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,notebooklm.google.com -> AI (acl4ssr-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebooklm.google.com -> AI (acl4ssr-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 890. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,ai.google.dev -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ai.google.dev -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 891. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,aistudio.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aistudio.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 892. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,antigravity.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,antigravity.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 893. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,antigravity.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,antigravity.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 894. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,flow.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,flow.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 895. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,flow.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,flow.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 896. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,gemini.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gemini.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 897. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,jules.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,jules.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 898. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,jules.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,jules.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 899. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,labs.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labs.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 900. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,labs.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labs.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 901. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,notebook.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebook.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 902. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,notebook.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,notebook.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 903. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,opal.google -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,opal.google -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 904. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,opal.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,opal.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 905. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,stitch.withgoogle.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,stitch.withgoogle.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 906. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,aicode.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aicode.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 907. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,aicode.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aicode.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 908. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,aicode.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aicode.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 909. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,aida.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aida.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 910. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,aisandbox-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,aisandbox-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 911. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alkalicore-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalicore-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 912. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 913. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alkalimakersuiteapplets.pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuiteapplets.pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 914. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alkalimakersuiteapplets.pa.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,alkalimakersuiteapplets.pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 915. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,antigravity-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,antigravity-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 916. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,antigravity.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,antigravity.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 917. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,appsgenaiserver-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 918. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,appsgenaiserver-pa.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 919. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,appsgenaiserver-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,appsgenaiserver-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 920. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,cloudaicompanion.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,cloudaicompanion.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 921. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,cloudcode-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,cloudcode-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 922. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,daily-cloudcode-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,daily-cloudcode-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 923. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,geller-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,geller-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 924. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,labstailwind.pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,labstailwind.pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 925. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,notebooklm.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,notebooklm.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 926. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,proactivebackend-pa.googleapis.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,proactivebackend-pa.googleapis.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 927. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,webchannel-alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,webchannel-alkalimakersuite-pa.clients.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 928. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,webchannel-alkalimakersuite-pa.clients6.google.com -> AI (metacubex-ai)`
- decision: `ordered-overlap` -> `HOST,webchannel-alkalimakersuite-pa.clients6.google.com -> AI (metacubex-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 929. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,labstailwind.pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,labstailwind.pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 930. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,robinfrontend-pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,robinfrontend-pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 931. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,aisandbox-pa.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aisandbox-pa.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 932. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,aicode.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aicode.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 933. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,aida.googleapis.com -> AI (restore-published-ai)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,aida.googleapis.com -> AI (restore-published-ai)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 934. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,.facebook -> 全球加速 (rulego-proxy)`
- right: `HOST,graph.facebook.com -> AI (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,graph.facebook.com -> AI (rulego-ai-supplement)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## google-voice ↔ google

### 935. exact-policy / same-rule-different-policy
- left: `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)`
- right: `HOST,lens.l.google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)` (The configured business-category priority applies to this exact conflict.)

### 936. semantic-overlap / host-inside-host-suffix
- left: `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 937. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)`
- decision: `ordered-overlap` -> `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## google-voice ↔ proxy

### 938. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)`
- decision: `ordered-overlap` -> `HOST,lens.l.google.com -> 美国节点 (blackmatrix-google-voice)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## youtube ↔ google

### 939. exact-policy / same-rule-different-policy
- left: `IP-CIDR,172.110.32.0/21 -> YouTube (blackmatrix-youtube)`
- right: `IP-CIDR,172.110.32.0/21 -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `IP-CIDR,172.110.32.0/21 -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 940. exact-policy / same-rule-different-policy
- left: `IP-CIDR,216.73.80.0/20 -> YouTube (blackmatrix-youtube)`
- right: `IP-CIDR,216.73.80.0/20 -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `IP-CIDR,216.73.80.0/20 -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 941. exact-policy / same-rule-different-policy
- left: `IP6-CIDR,2620:120:e000::/40 -> YouTube (blackmatrix-youtube)`
- right: `IP6-CIDR,2620:120:e000::/40 -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `IP6-CIDR,2620:120:e000::/40 -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 942. semantic-overlap / host-inside-host-suffix
- left: `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 943. semantic-overlap / host-inside-host-suffix
- left: `HOST,yt3.googleusercontent.com -> YouTube (metacubex-youtube)`
- right: `HOST-SUFFIX,googleusercontent.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,yt3.googleusercontent.com -> YouTube (metacubex-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 944. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 945. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.offline-maps.gvt1.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,redirector.offline-maps.gvt1.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 946. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.gcpcdn.gvt1.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,redirector.gcpcdn.gvt1.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 947. semantic-overlap / host-inside-host-suffix
- left: `HOST,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 948. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.snap.gvt1.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,redirector.snap.gvt1.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 949. semantic-overlap / host-inside-host-suffix
- left: `HOST,beacons.gcp.gvt2.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,beacons.gcp.gvt2.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 950. semantic-overlap / host-inside-host-suffix
- left: `HOST,beacons2.gvt2.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,beacons2.gvt2.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 951. semantic-overlap / host-inside-host-suffix
- left: `HOST,beacons3.gvt2.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,beacons3.gvt2.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 952. semantic-overlap / host-inside-host-suffix
- left: `HOST,beacons.gvt2.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,beacons.gvt2.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 953. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,beacons.gcp.gvt2.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,beacons.gcp.gvt2.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 954. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,beacons.gvt2.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,beacons.gvt2.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 955. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,beacons2.gvt2.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,beacons2.gvt2.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 956. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,beacons3.gvt2.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,beacons3.gvt2.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 957. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 958. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gcp.gvt2.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt2.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gcp.gvt2.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 959. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 960. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,wide-youtube.l.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,wide-youtube.l.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 961. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtube-ui.l.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtube-ui.l.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 962. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtube.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtube.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 963. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtubeembeddedplayer.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubeembeddedplayer.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 964. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 965. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,redirector.gcpcdn.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.gcpcdn.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 966. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 967. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,redirector.offline-maps.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.offline-maps.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 968. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,redirector.snap.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.snap.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 969. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 970. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googlevideo.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlevideo.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 971. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 972. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,wide-youtube.l.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,wide-youtube.l.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 973. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtube-ui.l.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtube-ui.l.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 974. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtube.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtube.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 975. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtubeembeddedplayer.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubeembeddedplayer.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 976. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 977. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,yt3.googleusercontent.com -> YouTube (metacubex-youtube)`
- decision: `ordered-overlap` -> `HOST,yt3.googleusercontent.com -> YouTube (metacubex-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## youtube ↔ global-media

### 978. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,googlevideo.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,googlevideo.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,googlevideo.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 979. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,withyoutube.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,withyoutube.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,withyoutube.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 980. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,youtu.be -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtu.be -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,youtu.be -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 981. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,youtube.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtube.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,youtube.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 982. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,youtubeeducation.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtubeeducation.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,youtubeeducation.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 983. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,youtubegaming.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtubegaming.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,youtubegaming.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 984. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,youtubekids.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtubekids.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,youtubekids.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 985. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,youtube-nocookie.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtube-nocookie.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,youtube-nocookie.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 986. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,yt.be -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,yt.be -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,yt.be -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 987. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,ytimg.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,ytimg.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,ytimg.com -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 988. exact-policy / same-rule-different-policy
- left: `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- right: `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 989. exact-policy / same-rule-different-policy
- left: `HOST,yt3.ggpht.com -> YouTube (blackmatrix-youtube)`
- right: `HOST,yt3.ggpht.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST,yt3.ggpht.com -> YouTube (blackmatrix-youtube)` (An explicit value-category override applies to this exact conflict.)

### 990. semantic-overlap / host-inside-host-suffix
- left: `HOST,music.youtube.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtube.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,music.youtube.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 991. semantic-overlap / host-inside-host-suffix
- left: `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 992. semantic-overlap / host-inside-host-suffix
- left: `HOST,yt3.ggpht.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,ggpht.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ggpht.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 993. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,ads.youtube.com -> YouTube (metacubex-youtube)`
- right: `HOST-SUFFIX,youtube.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ads.youtube.com -> YouTube (metacubex-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 994. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,withyoutube.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 995. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtube.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 996. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtubeeducation.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 997. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtubegaming.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 998. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtubekids.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 999. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtube-nocookie.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1000. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)`
- right: `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,youtube -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1001. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,youtube.* -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,youtube.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-WILDCARD,youtube.* -> YouTube (blackmatrix-youtube)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## youtube ↔ proxy

### 1002. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)`
- right: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,gvt1.com -> YouTube (blackmatrix-youtube)` (The configured business-category priority applies to this exact conflict.)

### 1003. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1004. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlevideo.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlevideo.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1005. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,video.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1006. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,wide-youtube.l.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,wide-youtube.l.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1007. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,youtube-ui.l.google.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtube-ui.l.google.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1008. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,youtube.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtube.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1009. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,youtubeembeddedplayer.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubeembeddedplayer.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1010. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,youtubei.googleapis.com -> YouTube (blackmatrix-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1011. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,yt3.googleusercontent.com -> YouTube (metacubex-youtube)`
- decision: `ordered-overlap` -> `HOST,yt3.googleusercontent.com -> YouTube (metacubex-youtube)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## netflix ↔ global-media

### 1012. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,fast.com -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,fast.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,fast.com -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1013. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,netflix.com -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,netflix.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,netflix.com -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1014. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,netflix.net -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,netflix.net -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,netflix.net -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1015. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,nflxext.com -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,nflxext.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,nflxext.com -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1016. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,nflximg.com -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,nflximg.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,nflximg.com -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1017. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,nflximg.net -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,nflximg.net -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,nflximg.net -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1018. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,nflxso.net -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,nflxso.net -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,nflxso.net -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1019. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,nflxvideo.net -> Netflix (blackmatrix-netflix)`
- right: `HOST-SUFFIX,nflxvideo.net -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-SUFFIX,nflxvideo.net -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1020. exact-policy / same-rule-different-policy
- left: `HOST-KEYWORD,netflixdnstest -> Netflix (blackmatrix-netflix)`
- right: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-KEYWORD,netflixdnstest -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1021. exact-policy / same-rule-different-policy
- left: `HOST-KEYWORD,apiproxy-device-prod-nlb- -> Netflix (blackmatrix-netflix)`
- right: `HOST-KEYWORD,apiproxy-device-prod-nlb- -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-KEYWORD,apiproxy-device-prod-nlb- -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1022. exact-policy / same-rule-different-policy
- left: `HOST-KEYWORD,dualstack.apiproxy- -> Netflix (blackmatrix-netflix)`
- right: `HOST-KEYWORD,dualstack.apiproxy- -> 国际媒体 (rulego-global-media)`
- decision: `prefer-category` -> `HOST-KEYWORD,dualstack.apiproxy- -> Netflix (blackmatrix-netflix)` (The configured business-category priority applies to this exact conflict.)

### 1023. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apiproxy-device-prod-nlb- -> Netflix (blackmatrix-netflix)`
- right: `HOST-KEYWORD,apiproxy-device-prod-nlb- -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,apiproxy-device-prod-nlb- -> Netflix (blackmatrix-netflix)` (Both rules are retained. The configured business-category priority provides the first-match order.)

### 1024. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,dualstack.apiproxy- -> Netflix (blackmatrix-netflix)`
- right: `HOST-KEYWORD,dualstack.apiproxy- -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,dualstack.apiproxy- -> Netflix (blackmatrix-netflix)` (Both rules are retained. The configured business-category priority provides the first-match order.)

### 1025. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> Netflix (blackmatrix-netflix)`
- right: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,netflixdnstest -> Netflix (blackmatrix-netflix)` (Both rules are retained. The configured business-category priority provides the first-match order.)

### 1026. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest0.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest0.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1027. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest1.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest1.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1028. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest10.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest10.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1029. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest2.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest2.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1030. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest3.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest3.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1031. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest4.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest4.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1032. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest5.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest5.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1033. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest6.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest6.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1034. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest7.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest7.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1035. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest8.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest8.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1036. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,netflixdnstest9.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,netflixdnstest9.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1037. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,netflixdnstest -> 国际媒体 (rulego-global-media)`
- right: `HOST-WILDCARD,netflixdnstest*.com -> Netflix (blackmatrix-netflix)`
- decision: `ordered-overlap` -> `HOST-WILDCARD,netflixdnstest*.com -> Netflix (blackmatrix-netflix)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## telegram ↔ social

### 1038. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,instanttelegram.com -> 全球加速 (blackmatrix-social-facebook)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,instanttelegram.com -> 全球加速 (blackmatrix-social-facebook)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## telegram ↔ proxy

### 1039. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,cdn-telegram.org -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,cdn-telegram.org -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,cdn-telegram.org -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1040. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,comments.app -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,comments.app -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,comments.app -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1041. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,graph.org -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,graph.org -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,graph.org -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1042. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,legra.ph -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,legra.ph -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,legra.ph -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1043. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,quiz.directory -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,quiz.directory -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,quiz.directory -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1044. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,t.me -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,t.me -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,t.me -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1045. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,tdesktop.com -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,tdesktop.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,tdesktop.com -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1046. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telegra.ph -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telegra.ph -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telegra.ph -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1047. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telegram.dog -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telegram.dog -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telegram.dog -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1048. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telegram.me -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telegram.me -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telegram.me -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1049. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telegram.org -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telegram.org -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telegram.org -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1050. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telegram.space -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telegram.space -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telegram.space -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1051. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telegram-cdn.org -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telegram-cdn.org -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telegram-cdn.org -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1052. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,telesco.pe -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,telesco.pe -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,telesco.pe -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1053. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,tg.dev -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,tg.dev -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,tg.dev -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1054. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,tx.me -> 电报代理 (blackmatrix-telegram)`
- right: `HOST-SUFFIX,tx.me -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,tx.me -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1055. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.108.56.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.56.0/22 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.108.56.0/22 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1056. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.108.4.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.4.0/22 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.108.4.0/22 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1057. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.108.8.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.8.0/22 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.108.8.0/22 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1058. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.108.16.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.16.0/22 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.108.16.0/22 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1059. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.108.12.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.12.0/22 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.108.12.0/22 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1060. exact-policy / same-rule-different-policy
- left: `IP-CIDR,149.154.160.0/20 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,149.154.160.0/20 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,149.154.160.0/20 -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1061. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.105.192.0/23 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.105.192.0/23 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.105.192.0/23 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1062. exact-policy / same-rule-different-policy
- left: `IP-CIDR,91.108.20.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.20.0/22 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,91.108.20.0/22 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1063. exact-policy / same-rule-different-policy
- left: `IP-CIDR,185.76.151.0/24 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,185.76.151.0/24 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP-CIDR,185.76.151.0/24 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1064. exact-policy / same-rule-different-policy
- left: `IP6-CIDR,2001:b28:f23d::/48 -> 电报代理 (restore-published-telegram)`
- right: `IP6-CIDR,2001:b28:f23d::/48 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP6-CIDR,2001:b28:f23d::/48 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1065. exact-policy / same-rule-different-policy
- left: `IP6-CIDR,2001:b28:f23f::/48 -> 电报代理 (blackmatrix-telegram)`
- right: `IP6-CIDR,2001:b28:f23f::/48 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP6-CIDR,2001:b28:f23f::/48 -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1066. exact-policy / same-rule-different-policy
- left: `IP6-CIDR,2001:67c:4e8::/48 -> 电报代理 (blackmatrix-telegram)`
- right: `IP6-CIDR,2001:67c:4e8::/48 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP6-CIDR,2001:67c:4e8::/48 -> 电报代理 (blackmatrix-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1067. exact-policy / same-rule-different-policy
- left: `IP6-CIDR,2001:b28:f23c::/48 -> 电报代理 (restore-published-telegram)`
- right: `IP6-CIDR,2001:b28:f23c::/48 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP6-CIDR,2001:b28:f23c::/48 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1068. exact-policy / same-rule-different-policy
- left: `IP6-CIDR,2a0a:f280::/32 -> 电报代理 (restore-published-telegram)`
- right: `IP6-CIDR,2a0a:f280::/32 -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `IP6-CIDR,2a0a:f280::/32 -> 电报代理 (restore-published-telegram)` (The configured business-category priority applies to this exact conflict.)

### 1069. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,cdn-telegram.org -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cdn-telegram.org -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1070. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,telegram.dog -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,telegram.dog -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1071. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,telegram.me -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,telegram.me -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1072. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,telegram.org -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,telegram.org -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1073. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,telegram.space -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,telegram.space -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1074. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,telegram -> 电报代理 (restore-published-telegram)`
- right: `HOST-SUFFIX,telegram-cdn.org -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,telegram-cdn.org -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1075. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.0.0/16 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,91.108.56.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.56.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1076. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.0.0/16 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,91.108.4.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.4.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1077. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.0.0/16 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,91.108.8.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.8.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1078. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.0.0/16 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,91.108.16.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.16.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1079. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.0.0/16 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,91.108.12.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.12.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1080. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.0.0/16 -> 电报代理 (blackmatrix-telegram)`
- right: `IP-CIDR,91.108.20.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.20.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1081. semantic-overlap / ip-cidr-overlap
- left: `IP6-CIDR,2001:b28:f23c::/47 -> 电报代理 (blackmatrix-telegram)`
- right: `IP6-CIDR,2001:b28:f23d::/48 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP6-CIDR,2001:b28:f23d::/48 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1082. semantic-overlap / ip-cidr-overlap
- left: `IP6-CIDR,2001:b28:f23c::/47 -> 电报代理 (blackmatrix-telegram)`
- right: `IP6-CIDR,2001:b28:f23c::/48 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP6-CIDR,2001:b28:f23c::/48 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1083. semantic-overlap / ip-cidr-overlap
- left: `IP6-CIDR,2a0a:f280::/29 -> 电报代理 (blackmatrix-telegram)`
- right: `IP6-CIDR,2a0a:f280::/32 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP6-CIDR,2a0a:f280::/32 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1084. semantic-overlap / ip-cidr-overlap
- left: `IP6-CIDR,2a0a:f280:203::/48 -> 电报代理 (restore-published-telegram)`
- right: `IP6-CIDR,2a0a:f280::/32 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP6-CIDR,2a0a:f280:203::/48 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1085. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.20.0/23 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.20.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.20.0/23 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1086. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.56.0/23 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.56.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.56.0/23 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1087. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,149.154.160.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,149.154.160.0/20 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,149.154.160.0/22 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1088. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,149.154.164.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,149.154.160.0/20 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,149.154.164.0/22 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1089. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,149.154.168.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,149.154.160.0/20 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,149.154.168.0/22 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1090. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,149.154.172.0/22 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,149.154.160.0/20 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,149.154.172.0/22 -> 电报代理 (restore-published-telegram)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1091. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.16.0/21 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.16.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.16.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1092. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.16.0/21 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.20.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.20.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1093. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.8.0/21 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.8.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.8.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1094. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,91.108.8.0/21 -> 电报代理 (restore-published-telegram)`
- right: `IP-CIDR,91.108.12.0/22 -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `IP-CIDR,91.108.12.0/22 -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## developer ↔ global-media

### 1095. semantic-overlap / host-inside-host-suffix
- left: `HOST,d2wy8f7a9ursnm.cloudfront.net -> 全球加速 (blackmatrix-developer-docker)`
- right: `HOST-SUFFIX,d2wy8f7a9ursnm.cloudfront.net -> 国际媒体 (blackmatrix-global-media-abema-tv)`
- decision: `ordered-overlap` -> `HOST,d2wy8f7a9ursnm.cloudfront.net -> 全球加速 (blackmatrix-developer-docker)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## developer ↔ china-services

### 1096. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- right: `HOST-SUFFIX,gitlab-assets.oss-cn-hongkong.aliyuncs.com -> 全球加速 (blackmatrix-developer-gitlab)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gitlab-assets.oss-cn-hongkong.aliyuncs.com -> 全球加速 (blackmatrix-developer-gitlab)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## github ↔ microsoft

### 1097. semantic-overlap / host-inside-host-suffix
- left: `HOST,production-copilot-host-westus.webpubsub.azure.com -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,azure.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,production-copilot-host-westus.webpubsub.azure.com -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1098. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa0.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa0.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1099. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa1.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa1.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1100. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa10.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa10.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1101. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa11.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa11.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1102. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa12.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa12.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1103. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa13.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa13.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1104. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa14.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa14.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1105. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa15.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa15.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1106. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa16.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa16.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1107. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa17.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa17.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1108. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa18.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa18.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1109. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa19.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa19.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1110. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa2.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa2.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1111. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa3.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa3.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1112. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa4.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa4.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1113. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa5.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa5.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1114. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa6.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa6.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1115. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa7.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa7.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1116. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa8.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa8.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1117. semantic-overlap / host-inside-host-suffix
- left: `HOST,productionresultssa9.blob.core.windows.net -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,productionresultssa9.blob.core.windows.net -> GitHub (metacubex-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## github ↔ china-services

### 1118. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,aliyuncs.com -> direct (blackmatrix-china-services-alibaba)`
- right: `HOST-SUFFIX,github-avatars.oss-cn-hongkong.aliyuncs.com -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,github-avatars.oss-cn-hongkong.aliyuncs.com -> GitHub (blackmatrix-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## github ↔ proxy

### 1119. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,git.io -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,git.io -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,git.io -> GitHub (blackmatrix-github)` (The configured business-category priority applies to this exact conflict.)

### 1120. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,github.blog -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,github.blog -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,github.blog -> GitHub (blackmatrix-github)` (An explicit value-category override applies to this exact conflict.)

### 1121. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,github.com -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,github.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,github.com -> GitHub (blackmatrix-github)` (An explicit value-category override applies to this exact conflict.)

### 1122. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,github.io -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,github.io -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,github.io -> GitHub (blackmatrix-github)` (An explicit value-category override applies to this exact conflict.)

### 1123. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,githubassets.com -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,githubassets.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,githubassets.com -> GitHub (blackmatrix-github)` (An explicit value-category override applies to this exact conflict.)

### 1124. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,githubusercontent.com -> GitHub (blackmatrix-github)` (An explicit value-category override applies to this exact conflict.)

### 1125. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-telemetry-service.githubusercontent.com -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,copilot-telemetry-service.githubusercontent.com -> GitHub (metacubex-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1126. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot-telemetry.githubusercontent.com -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,copilot-telemetry.githubusercontent.com -> GitHub (metacubex-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1127. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,cafe.github.com -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,github.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cafe.github.com -> GitHub (metacubex-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1128. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,collector.github.com -> GitHub (metacubex-github)`
- right: `HOST-SUFFIX,github.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,collector.github.com -> GitHub (metacubex-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1129. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,freetls.fastly.net -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,github-atom-io-herokuapp-com.freetls.fastly.net -> GitHub (blackmatrix-github)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,github-atom-io-herokuapp-com.freetls.fastly.net -> GitHub (blackmatrix-github)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1130. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,github.blog -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1131. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,github.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1132. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,github.io -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1133. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,githubassets.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1134. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST-SUFFIX,githubusercontent.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1135. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,github -> GitHub (blackmatrix-github)`
- right: `HOST,github.global.ssl.fastly.net -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,github -> GitHub (blackmatrix-github)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## apple-cn ↔ apple

### 1136. exact-policy / same-rule-different-policy
- left: `HOST,guzzoni.apple.com -> 苹果服务 (rulego-ai-supplement)`
- right: `HOST,guzzoni.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `prefer-category` -> `HOST,guzzoni.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1137. exact-policy / same-rule-different-policy
- left: `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,apps.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1138. exact-policy / same-rule-different-policy
- left: `HOST,a1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,a1.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,a1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1139. exact-policy / same-rule-different-policy
- left: `HOST,a2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,a2.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,a2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1140. exact-policy / same-rule-different-policy
- left: `HOST,a3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,a3.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,a3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1141. exact-policy / same-rule-different-policy
- left: `HOST,a4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,a4.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,a4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1142. exact-policy / same-rule-different-policy
- left: `HOST,a5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,a5.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,a5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1143. exact-policy / same-rule-different-policy
- left: `HOST,adcdownload.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,adcdownload.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,adcdownload.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1144. exact-policy / same-rule-different-policy
- left: `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,adcdownload.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1145. exact-policy / same-rule-different-policy
- left: `HOST,amp-api-updates.apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,amp-api-updates.apps.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,amp-api-updates.apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1146. exact-policy / same-rule-different-policy
- left: `HOST,amp-api.media.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,amp-api.media.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,amp-api.media.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1147. exact-policy / same-rule-different-policy
- left: `HOST,app-site-association.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,app-site-association.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,app-site-association.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1148. exact-policy / same-rule-different-policy
- left: `HOST,appldnld.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,appldnld.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,appldnld.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1149. exact-policy / same-rule-different-policy
- left: `HOST,appldnld.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,appldnld.g.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,appldnld.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1150. exact-policy / same-rule-different-policy
- left: `HOST,appleid.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,appleid.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,appleid.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1151. exact-policy / same-rule-different-policy
- left: `HOST,apps.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,apps.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,apps.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1152. exact-policy / same-rule-different-policy
- left: `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1153. exact-policy / same-rule-different-policy
- left: `HOST,cdn-cn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn-cn1.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn-cn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1154. exact-policy / same-rule-different-policy
- left: `HOST,cdn-cn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn-cn2.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn-cn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1155. exact-policy / same-rule-different-policy
- left: `HOST,cdn-cn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn-cn3.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn-cn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1156. exact-policy / same-rule-different-policy
- left: `HOST,cdn-cn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn-cn4.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn-cn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1157. exact-policy / same-rule-different-policy
- left: `HOST,cdn.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1158. exact-policy / same-rule-different-policy
- left: `HOST,cdn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn1.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1159. exact-policy / same-rule-different-policy
- left: `HOST,cdn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn2.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1160. exact-policy / same-rule-different-policy
- left: `HOST,cdn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn3.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1161. exact-policy / same-rule-different-policy
- left: `HOST,cdn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdn4.apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1162. exact-policy / same-rule-different-policy
- left: `HOST,cds-cdn.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cds-cdn.v.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cds-cdn.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1163. exact-policy / same-rule-different-policy
- left: `HOST,cds.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cds.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cds.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1164. exact-policy / same-rule-different-policy
- left: `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cds.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1165. exact-policy / same-rule-different-policy
- left: `HOST,cdsassets.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cdsassets.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cdsassets.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1166. exact-policy / same-rule-different-policy
- left: `HOST,certs.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,certs.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,certs.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1167. exact-policy / same-rule-different-policy
- left: `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1168. exact-policy / same-rule-different-policy
- left: `HOST,cl1.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl1.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl1.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1169. exact-policy / same-rule-different-policy
- left: `HOST,cl2-cn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl2-cn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl2-cn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1170. exact-policy / same-rule-different-policy
- left: `HOST,cl2.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl2.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl2.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1171. exact-policy / same-rule-different-policy
- left: `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1172. exact-policy / same-rule-different-policy
- left: `HOST,cl3.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl3.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl3.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1173. exact-policy / same-rule-different-policy
- left: `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1174. exact-policy / same-rule-different-policy
- left: `HOST,cl4-cn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl4-cn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl4-cn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1175. exact-policy / same-rule-different-policy
- left: `HOST,cl4.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl4.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl4.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1176. exact-policy / same-rule-different-policy
- left: `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1177. exact-policy / same-rule-different-policy
- left: `HOST,cl5.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cl5.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cl5.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1178. exact-policy / same-rule-different-policy
- left: `HOST,clientflow.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,clientflow.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,clientflow.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1179. exact-policy / same-rule-different-policy
- left: `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,clientflow.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1180. exact-policy / same-rule-different-policy
- left: `HOST,cn-smp-paymentservices.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cn-smp-paymentservices.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cn-smp-paymentservices.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1181. exact-policy / same-rule-different-policy
- left: `HOST,configuration.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,configuration.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,configuration.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1182. exact-policy / same-rule-different-policy
- left: `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,configuration.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1183. exact-policy / same-rule-different-policy
- left: `HOST,crl.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,crl.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,crl.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1184. exact-policy / same-rule-different-policy
- left: `HOST,cstat.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cstat.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cstat.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1185. exact-policy / same-rule-different-policy
- left: `HOST,cstat.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,cstat.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,cstat.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1186. exact-policy / same-rule-different-policy
- left: `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1187. exact-policy / same-rule-different-policy
- left: `HOST,dejavu.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,dejavu.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,dejavu.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1188. exact-policy / same-rule-different-policy
- left: `HOST,download.developer.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,download.developer.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,download.developer.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1189. exact-policy / same-rule-different-policy
- left: `HOST,experiments.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,experiments.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,experiments.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1190. exact-policy / same-rule-different-policy
- left: `HOST,gs-loc-cn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gs-loc-cn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gs-loc-cn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1191. exact-policy / same-rule-different-policy
- left: `HOST,gs-loc.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gs-loc.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gs-loc.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1192. exact-policy / same-rule-different-policy
- left: `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1193. exact-policy / same-rule-different-policy
- left: `HOST,gsp12-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp12-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp12-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1194. exact-policy / same-rule-different-policy
- left: `HOST,gsp13-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp13-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp13-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1195. exact-policy / same-rule-different-policy
- left: `HOST,gsp4-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp4-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp4-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1196. exact-policy / same-rule-different-policy
- left: `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1197. exact-policy / same-rule-different-policy
- left: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1198. exact-policy / same-rule-different-policy
- left: `HOST,gsp5-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp5-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp5-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1199. exact-policy / same-rule-different-policy
- left: `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1200. exact-policy / same-rule-different-policy
- left: `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1201. exact-policy / same-rule-different-policy
- left: `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1202. exact-policy / same-rule-different-policy
- left: `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1203. exact-policy / same-rule-different-policy
- left: `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1204. exact-policy / same-rule-different-policy
- left: `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1205. exact-policy / same-rule-different-policy
- left: `HOST,gspe19-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe19-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe19-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1206. exact-policy / same-rule-different-policy
- left: `HOST,gspe21-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe21-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe21-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1207. exact-policy / same-rule-different-policy
- left: `HOST,gspe35-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe35-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe35-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1208. exact-policy / same-rule-different-policy
- left: `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1209. exact-policy / same-rule-different-policy
- left: `HOST,guzzoni-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,guzzoni-apple-com.v.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,guzzoni-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1210. exact-policy / same-rule-different-policy
- left: `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,guzzoni.smoot.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1211. exact-policy / same-rule-different-policy
- left: `HOST,iadsdk.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,iadsdk.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,iadsdk.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1212. exact-policy / same-rule-different-policy
- left: `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1213. exact-policy / same-rule-different-policy
- left: `HOST,init-kt.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-kt.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-kt.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1214. exact-policy / same-rule-different-policy
- left: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1215. exact-policy / same-rule-different-policy
- left: `HOST,init-p01md.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-p01md.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-p01md.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1216. exact-policy / same-rule-different-policy
- left: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1217. exact-policy / same-rule-different-policy
- left: `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-p01st.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1218. exact-policy / same-rule-different-policy
- left: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1219. exact-policy / same-rule-different-policy
- left: `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init-s01st.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1220. exact-policy / same-rule-different-policy
- left: `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init.ess.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1221. exact-policy / same-rule-different-policy
- left: `HOST,iosapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)`
- right: `HOST,iosapps.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,iosapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1222. exact-policy / same-rule-different-policy
- left: `HOST,iosapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,iosapps.itunes.g.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,iosapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1223. exact-policy / same-rule-different-policy
- left: `HOST,ipcdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,ipcdn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,ipcdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1224. exact-policy / same-rule-different-policy
- left: `HOST,iphone-ld.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,iphone-ld.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,iphone-ld.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1225. exact-policy / same-rule-different-policy
- left: `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1226. exact-policy / same-rule-different-policy
- left: `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1227. exact-policy / same-rule-different-policy
- left: `HOST,is1-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is1-ssl.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is1-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1228. exact-policy / same-rule-different-policy
- left: `HOST,is1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is1.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1229. exact-policy / same-rule-different-policy
- left: `HOST,is2-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is2-ssl.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is2-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1230. exact-policy / same-rule-different-policy
- left: `HOST,is2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is2.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1231. exact-policy / same-rule-different-policy
- left: `HOST,is3-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is3-ssl.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is3-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1232. exact-policy / same-rule-different-policy
- left: `HOST,is3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is3.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1233. exact-policy / same-rule-different-policy
- left: `HOST,is4-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is4-ssl.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is4-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1234. exact-policy / same-rule-different-policy
- left: `HOST,is4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is4.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1235. exact-policy / same-rule-different-policy
- left: `HOST,is5-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is5-ssl.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is5-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1236. exact-policy / same-rule-different-policy
- left: `HOST,is5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,is5.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,is5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1237. exact-policy / same-rule-different-policy
- left: `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1238. exact-policy / same-rule-different-policy
- left: `HOST,itunesconnect.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,itunesconnect.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,itunesconnect.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1239. exact-policy / same-rule-different-policy
- left: `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,mesu-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1240. exact-policy / same-rule-different-policy
- left: `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,mesu-china.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1241. exact-policy / same-rule-different-policy
- left: `HOST,mesu.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,mesu.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,mesu.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1242. exact-policy / same-rule-different-policy
- left: `HOST,ml.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,ml.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,ml.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1243. exact-policy / same-rule-different-policy
- left: `HOST,music.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,music.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,music.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1244. exact-policy / same-rule-different-policy
- left: `HOST,ocsp.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,ocsp.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,ocsp.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1245. exact-policy / same-rule-different-policy
- left: `HOST,ocsp2.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,ocsp2.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,ocsp2.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1246. exact-policy / same-rule-different-policy
- left: `HOST,oscdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,oscdn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,oscdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1247. exact-policy / same-rule-different-policy
- left: `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,oscdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1248. exact-policy / same-rule-different-policy
- left: `HOST,osxapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)`
- right: `HOST,osxapps.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,osxapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1249. exact-policy / same-rule-different-policy
- left: `HOST,osxapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,osxapps.itunes.g.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,osxapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1250. exact-policy / same-rule-different-policy
- left: `HOST,pancake.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,pancake.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,pancake.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1251. exact-policy / same-rule-different-policy
- left: `HOST,pba0.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,pba0.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,pba0.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1252. exact-policy / same-rule-different-policy
- left: `HOST,probe.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,probe.siri.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,probe.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1253. exact-policy / same-rule-different-policy
- left: `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,prod-support.apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1254. exact-policy / same-rule-different-policy
- left: `HOST,publicassets.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,publicassets.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,publicassets.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1255. exact-policy / same-rule-different-policy
- left: `HOST,s.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,s.mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,s.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1256. exact-policy / same-rule-different-policy
- left: `HOST,seed-sequoia.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,seed-sequoia.siri.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,seed-sequoia.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1257. exact-policy / same-rule-different-policy
- left: `HOST,seed-swallow.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,seed-swallow.siri.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,seed-swallow.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1258. exact-policy / same-rule-different-policy
- left: `HOST,seed.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,seed.siri.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,seed.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1259. exact-policy / same-rule-different-policy
- left: `HOST,sequoia.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,sequoia.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,sequoia.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1260. exact-policy / same-rule-different-policy
- left: `HOST,sh-pod2-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,sh-pod2-smp-device.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,sh-pod2-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1261. exact-policy / same-rule-different-policy
- left: `HOST,shazam-insights.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,shazam-insights.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,shazam-insights.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1262. exact-policy / same-rule-different-policy
- left: `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,smp-device-content.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1263. exact-policy / same-rule-different-policy
- left: `HOST,static.gc.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,static.gc.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,static.gc.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1264. exact-policy / same-rule-different-policy
- left: `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1265. exact-policy / same-rule-different-policy
- left: `HOST,stocks-sparkline.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,stocks-sparkline.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,stocks-sparkline.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1266. exact-policy / same-rule-different-policy
- left: `HOST,store.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,store.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,store.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1267. exact-policy / same-rule-different-policy
- left: `HOST,store.apple.com.edgekey.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,store.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,store.apple.com.edgekey.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1268. exact-policy / same-rule-different-policy
- left: `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1269. exact-policy / same-rule-different-policy
- left: `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,store.storeimages.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1270. exact-policy / same-rule-different-policy
- left: `HOST,store.storeimages.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,store.storeimages.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,store.storeimages.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1271. exact-policy / same-rule-different-policy
- left: `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,support-china.apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1272. exact-policy / same-rule-different-policy
- left: `HOST,support.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,support.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,support.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1273. exact-policy / same-rule-different-policy
- left: `HOST,swallow-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swallow-apple-com.v.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swallow-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1274. exact-policy / same-rule-different-policy
- left: `HOST,swallow.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swallow.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swallow.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1275. exact-policy / same-rule-different-policy
- left: `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1276. exact-policy / same-rule-different-policy
- left: `HOST,swcatalog.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swcatalog.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swcatalog.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1277. exact-policy / same-rule-different-policy
- left: `HOST,swcdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swcdn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swcdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1278. exact-policy / same-rule-different-policy
- left: `HOST,swcdn.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swcdn.g.aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swcdn.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1279. exact-policy / same-rule-different-policy
- left: `HOST,swdist.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swdist.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swdist.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1280. exact-policy / same-rule-different-policy
- left: `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swdist.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1281. exact-policy / same-rule-different-policy
- left: `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swscan-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1282. exact-policy / same-rule-different-policy
- left: `HOST,swscan.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,swscan.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,swscan.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1283. exact-policy / same-rule-different-policy
- left: `HOST,sylvan.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,sylvan.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,sylvan.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1284. exact-policy / same-rule-different-policy
- left: `HOST,tj-pod1-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,tj-pod1-smp-device.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,tj-pod1-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1285. exact-policy / same-rule-different-policy
- left: `HOST,updates-http.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,updates-http.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,updates-http.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1286. exact-policy / same-rule-different-policy
- left: `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1287. exact-policy / same-rule-different-policy
- left: `HOST,updates.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,updates.cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,updates.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1288. exact-policy / same-rule-different-policy
- left: `HOST,valid.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,valid.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,valid.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1289. exact-policy / same-rule-different-policy
- left: `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,valid.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1290. exact-policy / same-rule-different-policy
- left: `HOST,weather-data.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,weather-data.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,weather-data.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1291. exact-policy / same-rule-different-policy
- left: `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,weather-data.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1292. exact-policy / same-rule-different-policy
- left: `HOST,weather-map.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,weather-map.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,weather-map.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1293. exact-policy / same-rule-different-policy
- left: `HOST,weather-map2.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,weather-map2.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,weather-map2.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1294. exact-policy / same-rule-different-policy
- left: `HOST,weatherkit.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,weatherkit.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,weatherkit.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1295. exact-policy / same-rule-different-policy
- left: `HOST,www.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,www.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,www.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1296. exact-policy / same-rule-different-policy
- left: `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1297. exact-policy / same-rule-different-policy
- left: `HOST,xp.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,xp.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,xp.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1298. exact-policy / same-rule-different-policy
- left: `HOST,devimages-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,devimages-cdn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,devimages-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1299. exact-policy / same-rule-different-policy
- left: `HOST,devstreaming-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,devstreaming-cdn.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,devstreaming-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1300. exact-policy / same-rule-different-policy
- left: `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1301. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,apple-dns.com.cn -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,apple-dns.com.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST-SUFFIX,apple-dns.com.cn -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1302. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,apple.com.cn -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,apple.com.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST-SUFFIX,apple.com.cn -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1303. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,icloud.com.cn -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,icloud.com.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST-SUFFIX,icloud.com.cn -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1304. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,itunesradio.com.cn -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,itunesradio.com.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `prefer-category` -> `HOST-SUFFIX,itunesradio.com.cn -> 苹果直连 (custom-apple-cn)` (The configured business-category priority applies to this exact conflict.)

### 1305. semantic-overlap / host-inside-host-suffix
- left: `HOST,iadsdk.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iadsdk.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1306. semantic-overlap / host-inside-host-suffix
- left: `HOST,guzzoni.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,guzzoni.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1307. semantic-overlap / host-inside-host-suffix
- left: `HOST,a1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,a1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1308. semantic-overlap / host-inside-host-suffix
- left: `HOST,a2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,a2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1309. semantic-overlap / host-inside-host-suffix
- left: `HOST,a3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,a3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1310. semantic-overlap / host-inside-host-suffix
- left: `HOST,a4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,a4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1311. semantic-overlap / host-inside-host-suffix
- left: `HOST,a5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,a5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1312. semantic-overlap / host-inside-host-suffix
- left: `HOST,adcdownload.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,adcdownload.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1313. semantic-overlap / host-inside-host-suffix
- left: `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1314. semantic-overlap / host-inside-host-suffix
- left: `HOST,amp-api-updates.apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apps.apple.com -> 苹果服务 (blackmatrix-apple-proxy)`
- decision: `ordered-overlap` -> `HOST,amp-api-updates.apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1315. semantic-overlap / host-inside-host-suffix
- left: `HOST,amp-api-updates.apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,amp-api-updates.apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1316. semantic-overlap / host-inside-host-suffix
- left: `HOST,amp-api.media.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,amp-api.media.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1317. semantic-overlap / host-inside-host-suffix
- left: `HOST,app-site-association.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,app-site-association.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1318. semantic-overlap / host-inside-host-suffix
- left: `HOST,appldnld.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,appldnld.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1319. semantic-overlap / host-inside-host-suffix
- left: `HOST,appldnld.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,appldnld.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1320. semantic-overlap / host-inside-host-suffix
- left: `HOST,appleid.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,appleid.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1321. semantic-overlap / host-inside-host-suffix
- left: `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apps.apple.com -> 苹果服务 (blackmatrix-apple-proxy)`
- decision: `ordered-overlap` -> `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1322. semantic-overlap / host-inside-host-suffix
- left: `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1323. semantic-overlap / host-inside-host-suffix
- left: `HOST,apps.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apps.mzstatic.com -> 苹果服务 (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,apps.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1324. semantic-overlap / host-inside-host-suffix
- left: `HOST,apps.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,apps.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1325. semantic-overlap / host-inside-host-suffix
- left: `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1326. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn-cn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn-cn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1327. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn-cn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn-cn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1328. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn-cn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn-cn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1329. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn-cn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn-cn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1330. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1331. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn1.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1332. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn2.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1333. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn3.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1334. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple-mapkit.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdn4.apple-mapkit.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1335. semantic-overlap / host-inside-host-suffix
- left: `HOST,cds-cdn.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cds-cdn.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1336. semantic-overlap / host-inside-host-suffix
- left: `HOST,cds.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cds.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1337. semantic-overlap / host-inside-host-suffix
- left: `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1338. semantic-overlap / host-inside-host-suffix
- left: `HOST,cdsassets.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cdsassets.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1339. semantic-overlap / host-inside-host-suffix
- left: `HOST,certs.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,certs.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1340. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1341. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl1.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl1.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1342. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl2-cn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl2-cn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1343. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl2.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl2.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1344. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl2.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl2.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1345. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1346. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl3.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl3.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1347. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1348. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl4-cn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl4-cn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1349. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl4.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl4.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1350. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1351. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl5.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cl5.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1352. semantic-overlap / host-inside-host-suffix
- left: `HOST,clientflow.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,clientflow.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1353. semantic-overlap / host-inside-host-suffix
- left: `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1354. semantic-overlap / host-inside-host-suffix
- left: `HOST,cn-smp-paymentservices.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cn-smp-paymentservices.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1355. semantic-overlap / host-inside-host-suffix
- left: `HOST,configuration.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,configuration.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1356. semantic-overlap / host-inside-host-suffix
- left: `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1357. semantic-overlap / host-inside-host-suffix
- left: `HOST,crl.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,crl.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1358. semantic-overlap / host-inside-host-suffix
- left: `HOST,cstat.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cstat.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1359. semantic-overlap / host-inside-host-suffix
- left: `HOST,cstat.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,cstat.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1360. semantic-overlap / host-inside-host-suffix
- left: `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1361. semantic-overlap / host-inside-host-suffix
- left: `HOST,dejavu.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,dejavu.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1362. semantic-overlap / host-inside-host-suffix
- left: `HOST,devimages-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,devimages-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1363. semantic-overlap / host-inside-host-suffix
- left: `HOST,devstreaming-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,devstreaming-cdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1364. semantic-overlap / host-inside-host-suffix
- left: `HOST,download.developer.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,download.developer.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1365. semantic-overlap / host-inside-host-suffix
- left: `HOST,experiments.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,experiments.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1366. semantic-overlap / host-inside-host-suffix
- left: `HOST,gs-loc-cn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gs-loc-cn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1367. semantic-overlap / host-inside-host-suffix
- left: `HOST,gs-loc.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gs-loc.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1368. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1369. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp11-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp11-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1370. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp12-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp12-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1371. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp13-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp13-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1372. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp4-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1373. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1374. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp5-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp5-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1375. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1376. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1377. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1378. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1379. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1380. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1381. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1382. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe21-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe21-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1383. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe35-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe35-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1384. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1385. semantic-overlap / host-inside-host-suffix
- left: `HOST,guzzoni-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,guzzoni-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1386. semantic-overlap / host-inside-host-suffix
- left: `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,smoot.apple.com -> 苹果服务 (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1387. semantic-overlap / host-inside-host-suffix
- left: `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1388. semantic-overlap / host-inside-host-suffix
- left: `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1389. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-kt.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-kt.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1390. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1391. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01md.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-p01md.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1392. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1393. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1394. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1395. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1396. semantic-overlap / host-inside-host-suffix
- left: `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1397. semantic-overlap / host-inside-host-suffix
- left: `HOST,iosapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iosapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1398. semantic-overlap / host-inside-host-suffix
- left: `HOST,ipcdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,ipcdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1399. semantic-overlap / host-inside-host-suffix
- left: `HOST,iphone-ld.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iphone-ld.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1400. semantic-overlap / host-inside-host-suffix
- left: `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1401. semantic-overlap / host-inside-host-suffix
- left: `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1402. semantic-overlap / host-inside-host-suffix
- left: `HOST,is1-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is1-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1403. semantic-overlap / host-inside-host-suffix
- left: `HOST,is1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is1.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1404. semantic-overlap / host-inside-host-suffix
- left: `HOST,is2-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is2-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1405. semantic-overlap / host-inside-host-suffix
- left: `HOST,is2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is2.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1406. semantic-overlap / host-inside-host-suffix
- left: `HOST,is3-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is3-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1407. semantic-overlap / host-inside-host-suffix
- left: `HOST,is3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is3.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1408. semantic-overlap / host-inside-host-suffix
- left: `HOST,is4-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is4-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1409. semantic-overlap / host-inside-host-suffix
- left: `HOST,is4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is4.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1410. semantic-overlap / host-inside-host-suffix
- left: `HOST,is5-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is5-ssl.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1411. semantic-overlap / host-inside-host-suffix
- left: `HOST,is5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,is5.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1412. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1413. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1414. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunesconnect.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,itunesconnect.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1415. semantic-overlap / host-inside-host-suffix
- left: `HOST,mensura.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mensura.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1416. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1417. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1418. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mesu.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1419. semantic-overlap / host-inside-host-suffix
- left: `HOST,ml.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,ml.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1420. semantic-overlap / host-inside-host-suffix
- left: `HOST,music.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,music.apple.com -> 苹果服务 (blackmatrix-apple-music)`
- decision: `ordered-overlap` -> `HOST,music.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1421. semantic-overlap / host-inside-host-suffix
- left: `HOST,music.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,music.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1422. semantic-overlap / host-inside-host-suffix
- left: `HOST,ocsp.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,ocsp.apple.com -> 苹果服务 (blackmatrix-apple-proxy)`
- decision: `ordered-overlap` -> `HOST,ocsp.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1423. semantic-overlap / host-inside-host-suffix
- left: `HOST,ocsp.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,ocsp.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1424. semantic-overlap / host-inside-host-suffix
- left: `HOST,ocsp2.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,ocsp2.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1425. semantic-overlap / host-inside-host-suffix
- left: `HOST,oscdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,oscdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1426. semantic-overlap / host-inside-host-suffix
- left: `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1427. semantic-overlap / host-inside-host-suffix
- left: `HOST,osxapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,osxapps.itunes.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1428. semantic-overlap / host-inside-host-suffix
- left: `HOST,pancake.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,pancake.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1429. semantic-overlap / host-inside-host-suffix
- left: `HOST,pba0.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,pba0.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1430. semantic-overlap / host-inside-host-suffix
- left: `HOST,probe.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,probe.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1431. semantic-overlap / host-inside-host-suffix
- left: `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1432. semantic-overlap / host-inside-host-suffix
- left: `HOST,publicassets.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,publicassets.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1433. semantic-overlap / host-inside-host-suffix
- left: `HOST,s.mzstatic.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,mzstatic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,s.mzstatic.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1434. semantic-overlap / host-inside-host-suffix
- left: `HOST,seed-sequoia.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,seed-sequoia.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1435. semantic-overlap / host-inside-host-suffix
- left: `HOST,seed-swallow.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,seed-swallow.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1436. semantic-overlap / host-inside-host-suffix
- left: `HOST,seed.siri.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,seed.siri.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1437. semantic-overlap / host-inside-host-suffix
- left: `HOST,sequoia.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,sequoia.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1438. semantic-overlap / host-inside-host-suffix
- left: `HOST,sh-pod2-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,sh-pod2-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1439. semantic-overlap / host-inside-host-suffix
- left: `HOST,shazam-insights.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,shazam-insights.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1440. semantic-overlap / host-inside-host-suffix
- left: `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1441. semantic-overlap / host-inside-host-suffix
- left: `HOST,static.gc.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,static.gc.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1442. semantic-overlap / host-inside-host-suffix
- left: `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1443. semantic-overlap / host-inside-host-suffix
- left: `HOST,stocks-sparkline.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,stocks-sparkline.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1444. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,store.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1445. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.apple.com.edgekey.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,store.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,store.apple.com.edgekey.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1446. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1447. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1448. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.storeimages.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,store.storeimages.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1449. semantic-overlap / host-inside-host-suffix
- left: `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1450. semantic-overlap / host-inside-host-suffix
- left: `HOST,support.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,support.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1451. semantic-overlap / host-inside-host-suffix
- left: `HOST,swallow-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swallow-apple-com.v.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1452. semantic-overlap / host-inside-host-suffix
- left: `HOST,swallow.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swallow.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1453. semantic-overlap / host-inside-host-suffix
- left: `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1454. semantic-overlap / host-inside-host-suffix
- left: `HOST,swcatalog.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swcatalog.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1455. semantic-overlap / host-inside-host-suffix
- left: `HOST,swcdn.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swcdn.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1456. semantic-overlap / host-inside-host-suffix
- left: `HOST,swcdn.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,aaplimg.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swcdn.g.aaplimg.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1457. semantic-overlap / host-inside-host-suffix
- left: `HOST,swdist.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swdist.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1458. semantic-overlap / host-inside-host-suffix
- left: `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1459. semantic-overlap / host-inside-host-suffix
- left: `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1460. semantic-overlap / host-inside-host-suffix
- left: `HOST,swscan.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,swscan.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1461. semantic-overlap / host-inside-host-suffix
- left: `HOST,sylvan.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,sylvan.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1462. semantic-overlap / host-inside-host-suffix
- left: `HOST,tj-pod1-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,tj-pod1-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1463. semantic-overlap / host-inside-host-suffix
- left: `HOST,updates-http.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,updates-http.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1464. semantic-overlap / host-inside-host-suffix
- left: `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1465. semantic-overlap / host-inside-host-suffix
- left: `HOST,updates.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,cdn-apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,updates.cdn-apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1466. semantic-overlap / host-inside-host-suffix
- left: `HOST,valid.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,valid.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1467. semantic-overlap / host-inside-host-suffix
- left: `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1468. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-data.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1469. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1470. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-map.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,weather-map.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1471. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-map2.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,weather-map2.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1472. semantic-overlap / host-inside-host-suffix
- left: `HOST,weatherkit.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,weatherkit.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1473. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,www.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1474. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1475. semantic-overlap / host-inside-host-suffix
- left: `HOST,xp.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,xp.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1476. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,gsp4-cn.ls.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1477. semantic-overlap / host-inside-host-suffix
- left: `HOST,iosapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,iosapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1478. semantic-overlap / host-inside-host-suffix
- left: `HOST,osxapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,osxapps.itunes.apple.com -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1479. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,cn.apple.com -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cn.apple.com -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1480. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,icloud.com.cn -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,mail.icloud.com.cn -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mail.icloud.com.cn -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1481. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1482. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1483. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1484. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1485. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1486. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1487. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1488. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1489. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1490. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1491. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1492. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1493. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1494. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1495. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1496. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1497. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1498. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1499. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1500. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1501. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1502. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1503. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1504. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1505. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1506. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1507. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1508. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1509. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1510. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1511. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1512. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,cl2.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,cl2.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1513. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1514. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1515. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,store.apple.com.edgekey.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,store.apple.com.edgekey.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1516. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1517. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1518. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1519. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,smp-device -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,sh-pod2-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,sh-pod2-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1520. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,smp-device -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1521. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,smp-device -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,tj-pod1-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,tj-pod1-smp-device.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1522. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,apple.* -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,apple.com.cn -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com.cn -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1523. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,apple.com.* -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,apple.com.cn -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com.cn -> 苹果直连 (custom-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1524. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,init*.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1525. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,init*.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1526. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,init*.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1527. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,init*.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1528. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,init*.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## apple-cn ↔ microsoft

### 1529. semantic-overlap / host-inside-host-suffix
- left: `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,adcdownload.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1530. semantic-overlap / host-inside-host-suffix
- left: `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1531. semantic-overlap / host-inside-host-suffix
- left: `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cds.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1532. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1533. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl2.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl2.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1534. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1535. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1536. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1537. semantic-overlap / host-inside-host-suffix
- left: `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,clientflow.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1538. semantic-overlap / host-inside-host-suffix
- left: `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,configuration.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1539. semantic-overlap / host-inside-host-suffix
- left: `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1540. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1541. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1542. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1543. semantic-overlap / host-inside-host-suffix
- left: `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1544. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1545. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1546. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1547. semantic-overlap / host-inside-host-suffix
- left: `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1548. semantic-overlap / host-inside-host-suffix
- left: `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1549. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,itunes-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1550. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,mesu-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1551. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,mesu-china.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1552. semantic-overlap / host-inside-host-suffix
- left: `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,oscdn.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1553. semantic-overlap / host-inside-host-suffix
- left: `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,prod-support.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1554. semantic-overlap / host-inside-host-suffix
- left: `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1555. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1556. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,store.storeimages.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1557. semantic-overlap / host-inside-host-suffix
- left: `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,support-china.apple-support.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1558. semantic-overlap / host-inside-host-suffix
- left: `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1559. semantic-overlap / host-inside-host-suffix
- left: `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,swdist.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1560. semantic-overlap / host-inside-host-suffix
- left: `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,swscan-cdn.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1561. semantic-overlap / host-inside-host-suffix
- left: `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1562. semantic-overlap / host-inside-host-suffix
- left: `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,valid.origin-apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1563. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1564. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## apple-cn ↔ china-direct

### 1565. exact-policy / same-rule-different-policy
- left: `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,init.ess.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)` (An explicit value-category override applies to this exact conflict.)

### 1566. exact-policy / same-rule-different-policy
- left: `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,itunes.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)` (An explicit value-category override applies to this exact conflict.)

### 1567. exact-policy / same-rule-different-policy
- left: `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,smp-device-content.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST,smp-device-content.apple.com -> 苹果直连 (metacubex-apple-cn)` (An explicit value-category override applies to this exact conflict.)

### 1568. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-data.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,weather-data.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1569. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-map.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,weather-map.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,weather-map.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1570. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ess.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init.ess.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1571. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,icloud.com.cn -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,icloud.com.cn -> 苹果直连 (custom-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1572. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,mail.icloud.com.cn -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mail.icloud.com.cn -> 苹果直连 (custom-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1573. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1574. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp11-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp11-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1575. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp12-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp12-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1576. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp13-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp13-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1577. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp4-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1578. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1579. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp5-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp5-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1580. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1581. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1582. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1583. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1584. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe19-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1585. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe21-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe21-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1586. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe35-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe35-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1587. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1588. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果直连 (custom-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1589. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,push.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-p01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1590. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,push.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)`
- decision: `ordered-overlap` -> `HOST,init-s01st.push.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## apple-cn ↔ proxy

### 1591. exact-policy / same-rule-different-policy
- left: `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,apps.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apps.apple.com -> 苹果直连 (metacubex-apple-cn)` (An explicit value-category override applies to this exact conflict.)

### 1592. exact-policy / same-rule-different-policy
- left: `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST,itunes.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,itunes.apple.com -> 苹果直连 (metacubex-apple-cn)` (An explicit value-category override applies to this exact conflict.)

### 1593. semantic-overlap / host-inside-host-suffix
- left: `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,guzzoni.smoot.apple.com -> 苹果直连 (metacubex-apple-cn)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## apple ↔ google

### 1594. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,crashlytics.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,crashlytics.com -> 谷歌服务 (blackmatrix-google)`
- decision: `prefer-category` -> `HOST-SUFFIX,crashlytics.com -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1595. semantic-overlap / host-inside-host-suffix
- left: `HOST,firebase-settings.crashlytics.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,crashlytics.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,firebase-settings.crashlytics.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1596. semantic-overlap / host-inside-host-suffix
- left: `HOST,update.crashlytics.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,crashlytics.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,update.crashlytics.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1597. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,crashlytics.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,firebase-settings.crashlytics.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,firebase-settings.crashlytics.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1598. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,crashlytics.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,update.crashlytics.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,update.crashlytics.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## apple ↔ microsoft

### 1599. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `prefer-category` -> `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)` (The configured business-category priority applies to this exact conflict.)

### 1600. semantic-overlap / host-inside-host-suffix
- left: `HOST,adcdownload.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,adcdownload.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1601. semantic-overlap / host-inside-host-suffix
- left: `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,bag-cdn.itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1602. semantic-overlap / host-inside-host-suffix
- left: `HOST,cds.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cds.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1603. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl1-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1604. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl3-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1605. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl4-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1606. semantic-overlap / host-inside-host-suffix
- left: `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,cl5-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1607. semantic-overlap / host-inside-host-suffix
- left: `HOST,clientflow.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,clientflow.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1608. semantic-overlap / host-inside-host-suffix
- left: `HOST,configuration.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,configuration.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1609. semantic-overlap / host-inside-host-suffix
- left: `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,dd-cdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1610. semantic-overlap / host-inside-host-suffix
- left: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1611. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1612. semantic-overlap / host-inside-host-suffix
- left: `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1613. semantic-overlap / host-inside-host-suffix
- left: `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,images.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1614. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,init-p01md-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1615. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,init-p01st-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1616. semantic-overlap / host-inside-host-suffix
- left: `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,init-s01st-lb.push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1617. semantic-overlap / host-inside-host-suffix
- left: `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,iphone-ld.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1618. semantic-overlap / host-inside-host-suffix
- left: `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1619. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,itunes-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1620. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,mesu-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1621. semantic-overlap / host-inside-host-suffix
- left: `HOST,mesu-china.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,mesu-china.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1622. semantic-overlap / host-inside-host-suffix
- left: `HOST,oscdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,oscdn.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1623. semantic-overlap / host-inside-host-suffix
- left: `HOST,prod-support.apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,prod-support.apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1624. semantic-overlap / host-inside-host-suffix
- left: `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,stocks-sparkline-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1625. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,store.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1626. semantic-overlap / host-inside-host-suffix
- left: `HOST,store.storeimages.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,store.storeimages.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1627. semantic-overlap / host-inside-host-suffix
- left: `HOST,support-china.apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,support-china.apple-support.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1628. semantic-overlap / host-inside-host-suffix
- left: `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,swcatalog-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1629. semantic-overlap / host-inside-host-suffix
- left: `HOST,swdist.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,swdist.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1630. semantic-overlap / host-inside-host-suffix
- left: `HOST,swscan-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,swscan-cdn.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1631. semantic-overlap / host-inside-host-suffix
- left: `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,updates-http.cdn-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1632. semantic-overlap / host-inside-host-suffix
- left: `HOST,valid.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,valid.origin-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1633. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-data.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1634. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,www.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1635. semantic-overlap / host-inside-host-suffix
- left: `HOST,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1636. semantic-overlap / host-inside-host-suffix
- left: `HOST,certs-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,certs-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1637. semantic-overlap / host-inside-host-suffix
- left: `HOST,courier-push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,courier-push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1638. semantic-overlap / host-inside-host-suffix
- left: `HOST,crl-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,crl-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1639. semantic-overlap / host-inside-host-suffix
- left: `HOST,e16991.b.akamaiedge.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,b.akamaiedge.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,e16991.b.akamaiedge.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1640. semantic-overlap / host-inside-host-suffix
- left: `HOST,icloud-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,icloud-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1641. semantic-overlap / host-inside-host-suffix
- left: `HOST,images.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,images.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1642. semantic-overlap / host-inside-host-suffix
- left: `HOST,ocsp-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,ocsp-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1643. semantic-overlap / host-inside-host-suffix
- left: `HOST,ocsp2-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,ocsp2-lb.apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1644. semantic-overlap / host-inside-host-suffix
- left: `HOST,pancake.cdn-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,pancake.cdn-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1645. semantic-overlap / host-inside-host-suffix
- left: `HOST,push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,push-apple.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1646. semantic-overlap / host-inside-host-suffix
- left: `HOST,www-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,www-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1647. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mail.me.com.akadns.net -> 苹果服务 (restore-published-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mail.me.com.akadns.net -> 苹果服务 (restore-published-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1648. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,akadns.net -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,me.com.akadns.net -> 苹果服务 (restore-published-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,me.com.akadns.net -> 苹果服务 (restore-published-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## apple ↔ global-media

### 1649. exact-policy / same-rule-different-policy
- left: `HOST,tv.applemusic.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,tv.applemusic.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST,tv.applemusic.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1650. exact-policy / same-rule-different-policy
- left: `HOST,play-edge.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,play-edge.itunes.apple.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST,play-edge.itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1651. exact-policy / same-rule-different-policy
- left: `HOST,uts-api.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,uts-api.itunes.apple.com -> 国际媒体 (rulego-global-media)`
- decision: `prefer-value-category` -> `HOST,uts-api.itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1652. semantic-overlap / host-inside-host-suffix
- left: `HOST,play-edge.itunes.apple.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,play-edge.itunes.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,play-edge.itunes.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1653. semantic-overlap / host-inside-host-suffix
- left: `HOST,play-edge.itunes.apple.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1654. semantic-overlap / host-inside-host-suffix
- left: `HOST,tv.applemusic.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,applemusic.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,applemusic.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1655. semantic-overlap / host-inside-host-suffix
- left: `HOST,uts-api.itunes.apple.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1656. semantic-overlap / host-inside-host-suffix
- left: `HOST,linear.tv.apple.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,tv.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tv.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1657. semantic-overlap / host-inside-host-suffix
- left: `HOST,linear.tv.apple.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## apple ↔ china-direct

### 1658. exact-policy / same-rule-different-policy
- left: `HOST,init.ess.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,init.ess.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST,init.ess.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1659. exact-policy / same-rule-different-policy
- left: `HOST,itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,itunes.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST,itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1660. exact-policy / same-rule-different-policy
- left: `HOST,smp-device-content.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,smp-device-content.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST,smp-device-content.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1661. exact-policy / same-rule-different-policy
- left: `HOST-KEYWORD,buy.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-KEYWORD,buy.itunes.apple.com -> direct (blackmatrix-direct)`
- decision: `prefer-value-category` -> `HOST-KEYWORD,buy.itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1662. semantic-overlap / host-inside-host-suffix
- left: `HOST,init.ess.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1663. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunes.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1664. semantic-overlap / host-inside-host-suffix
- left: `HOST,smp-device-content.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1665. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-data.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,weather-data.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,weather-data.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1666. semantic-overlap / host-inside-host-suffix
- left: `HOST,weather-map.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,weather-map.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,weather-map.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1667. semantic-overlap / host-inside-host-suffix
- left: `HOST,time.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1668. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,weather-analytics-events.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1669. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,weather-data.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1670. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,weather-map.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1671. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,buy.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-KEYWORD,buy.itunes.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,buy.itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1672. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,smp-device -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,smp-device-content.apple.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,smp-device -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1673. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1674. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,amp-api.podcasts.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,amp-api.podcasts.apple.com -> 苹果服务 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,amp-api.podcasts.apple.com -> 苹果服务 (rulego-proxy)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1675. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,api.smoot.apple.cn -> direct (blackmatrix-direct)`
- right: `HOST,api.smoot.apple.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,api.smoot.apple.cn -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1676. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ess.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,init.ess.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init.ess.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1677. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ess.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,amp-api.fitness.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,amp-api.fitness.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1678. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,gsa.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsa.apple.com -> 苹果服务 (custom-apple)`
- decision: `ordered-overlap` -> `HOST,gsa.apple.com -> 苹果服务 (custom-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1679. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,gateway.icloud.com -> 苹果服务 (rulego-ai-supplement)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gateway.icloud.com -> 苹果服务 (rulego-ai-supplement)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1680. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,gateway.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gateway.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1681. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,icloud-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,icloud-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1682. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,mask-api.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mask-api.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1683. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,mask-h2.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mask-h2.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1684. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,mask.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,mask.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1685. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,fmfmobile.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,fmfmobile.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1686. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,fmipmobile.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,fmipmobile.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1687. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,statici.icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,statici.icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1688. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST,www-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,www-cdn.icloud.com.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1689. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,applemx-icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,applemx-icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1690. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1691. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,icloud.com.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,icloud.com.cn -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1692. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,ios-icloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ios-icloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1693. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,wwwicloud.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,wwwicloud.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1694. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,icloud.com -> direct (blackmatrix-direct)`
- right: `HOST-WILDCARD,*-content.icloud.com.cn -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-WILDCARD,*-content.icloud.com.cn -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1695. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp10-ssl-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1696. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp12-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp12-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1697. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp13-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp13-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1698. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp4-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1699. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1700. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1701. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp5-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp5-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1702. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gsp85-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1703. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe11-2-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1704. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe12-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe12-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1705. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-2-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1706. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1707. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe19-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe19-cn.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1708. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe21-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe21-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1709. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe21.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe21.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1710. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe35-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe35-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1711. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe79-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1712. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe85-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe85-cn-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1713. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,gspe1-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,gspe1-ssl.ls.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1714. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,gsp4-cn.ls.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gsp4-cn.ls.apple.com.edgekey.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1715. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,ls.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,ls.apple.com.edgesuite.net -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ls.apple.com.edgesuite.net -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1716. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,push.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,init-p01st.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-p01st.push.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1717. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,push.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,init-s01st.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST,init-s01st.push.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1718. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,push.apple.com -> direct (blackmatrix-direct)`
- right: `HOST-WILDCARD,init*.push.apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-WILDCARD,init*.push.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## apple ↔ proxy

### 1719. exact-policy / same-rule-different-policy
- left: `HOST,testflight.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,testflight.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,testflight.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1720. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,appsto.re -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,appsto.re -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,appsto.re -> 苹果服务 (blackmatrix-apple)` (The configured business-category priority applies to this exact conflict.)

### 1721. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,smoot.apple.com -> 苹果服务 (rulego-ai-supplement)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,smoot.apple.com -> 苹果服务 (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 1722. exact-policy / same-rule-different-policy
- left: `HOST,beta.music.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,beta.music.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,beta.music.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1723. exact-policy / same-rule-different-policy
- left: `HOST,books.itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,books.itunes.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,books.itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1724. exact-policy / same-rule-different-policy
- left: `HOST,lookup-api.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,lookup-api.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,lookup-api.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1725. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.apple.com -> 苹果服务 (rulego-ai-supplement)`
- right: `HOST,apple-relay.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apple-relay.apple.com -> 苹果服务 (rulego-ai-supplement)` (An explicit value-category override applies to this exact conflict.)

### 1726. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.cloudflare.com -> 苹果服务 (custom-apple)`
- right: `HOST,apple-relay.cloudflare.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apple-relay.cloudflare.com -> 苹果服务 (custom-apple)` (An explicit value-category override applies to this exact conflict.)

### 1727. exact-policy / same-rule-different-policy
- left: `HOST,apple-relay.fastly-edge.com -> 苹果服务 (restore-published-apple)`
- right: `HOST,apple-relay.fastly-edge.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apple-relay.fastly-edge.com -> 苹果服务 (restore-published-apple)` (An explicit value-category override applies to this exact conflict.)

### 1728. exact-policy / same-rule-different-policy
- left: `HOST,cp4.cloudflare.com -> 苹果服务 (custom-apple)`
- right: `HOST,cp4.cloudflare.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,cp4.cloudflare.com -> 苹果服务 (custom-apple)` (An explicit value-category override applies to this exact conflict.)

### 1729. exact-policy / same-rule-different-policy
- left: `HOST,apps.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,apps.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apps.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1730. exact-policy / same-rule-different-policy
- left: `HOST,itunes.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,itunes.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,itunes.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1731. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,apple.news -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,apple.news -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,apple.news -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1732. exact-policy / same-rule-different-policy
- left: `HOST,news-assets.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,news-assets.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,news-assets.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1733. exact-policy / same-rule-different-policy
- left: `HOST,news-client.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,news-client.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,news-client.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1734. exact-policy / same-rule-different-policy
- left: `HOST,news-client-search.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,news-client-search.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,news-client-search.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1735. exact-policy / same-rule-different-policy
- left: `HOST,news-edge.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,news-edge.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,news-edge.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1736. exact-policy / same-rule-different-policy
- left: `HOST,news-events.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,news-events.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,news-events.apple.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1737. exact-policy / same-rule-different-policy
- left: `HOST,apple.comscoreresearch.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,apple.comscoreresearch.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,apple.comscoreresearch.com -> 苹果服务 (blackmatrix-apple)` (An explicit value-category override applies to this exact conflict.)

### 1738. semantic-overlap / host-inside-host-suffix
- left: `HOST,apple-relay.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1739. semantic-overlap / host-inside-host-suffix
- left: `HOST,apps.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apps.apple.com -> 苹果服务 (blackmatrix-apple-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apps.apple.com -> 苹果服务 (blackmatrix-apple-proxy)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1740. semantic-overlap / host-inside-host-suffix
- left: `HOST,apps.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1741. semantic-overlap / host-inside-host-suffix
- left: `HOST,guzzoni.smoot.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,guzzoni.smoot.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1742. semantic-overlap / host-inside-host-suffix
- left: `HOST,itunes.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1743. semantic-overlap / host-inside-host-suffix
- left: `HOST,api-p-ap-c.smoot.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,api-p-ap-c.smoot.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1744. semantic-overlap / host-inside-host-suffix
- left: `HOST,api-p-ap-d.smoot.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,api-p-ap-d.smoot.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1745. semantic-overlap / host-inside-host-suffix
- left: `HOST,api-p-ap-e.smoot.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,api-p-ap-e.smoot.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1746. semantic-overlap / host-inside-host-suffix
- left: `HOST,beta.music.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,music.apple.com -> 苹果服务 (blackmatrix-apple-music)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,music.apple.com -> 苹果服务 (blackmatrix-apple-music)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1747. semantic-overlap / host-inside-host-suffix
- left: `HOST,beta.music.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1748. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-client-search.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1749. semantic-overlap / host-inside-host-suffix
- left: `HOST,api-glb-sea.smoot.apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,api-glb-sea.smoot.apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1750. semantic-overlap / host-inside-host-suffix
- left: `HOST,apple.comscoreresearch.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.comscoreresearch.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.comscoreresearch.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1751. semantic-overlap / host-inside-host-suffix
- left: `HOST,books.itunes.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1752. semantic-overlap / host-inside-host-suffix
- left: `HOST,lookup-api.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1753. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-assets.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,news-assets.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,news-assets.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1754. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-assets.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1755. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-client.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,news-client.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,news-client.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1756. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-client.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1757. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-edge.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,news-edge.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,news-edge.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1758. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-edge.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1759. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-events.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,news-events.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,news-events.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1760. semantic-overlap / host-inside-host-suffix
- left: `HOST,news-events.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1761. semantic-overlap / host-inside-host-suffix
- left: `HOST,testflight.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1762. semantic-overlap / host-inside-host-suffix
- left: `HOST,facetime.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1763. semantic-overlap / host-inside-host-suffix
- left: `HOST,radio.itunes.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1764. semantic-overlap / host-inside-host-suffix
- left: `HOST,books.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1765. semantic-overlap / host-inside-host-suffix
- left: `HOST,tv.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,tv.apple.com -> 苹果服务 (blackmatrix-apple-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tv.apple.com -> 苹果服务 (blackmatrix-apple-media)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1766. semantic-overlap / host-inside-host-suffix
- left: `HOST,tv.apple.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1767. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,smoot.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apple.com -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1768. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,testflight -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,testflight.apple.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,testflight -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1769. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,apple.* -> 苹果服务 (blackmatrix-apple)`
- right: `HOST,apple.comscoreresearch.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-WILDCARD,apple.* -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1770. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,apple.* -> 苹果服务 (blackmatrix-apple)`
- right: `HOST-SUFFIX,apple.news -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-WILDCARD,apple.* -> 苹果服务 (blackmatrix-apple)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## social ↔ google

### 1771. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,discord-attachments-uploads-prd.storage.googleapis.com -> 全球加速 (blackmatrix-social-discord)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,discord-attachments-uploads-prd.storage.googleapis.com -> 全球加速 (blackmatrix-social-discord)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1772. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,discordapp.page.link -> 全球加速 (blackmatrix-social-discord)`
- right: `HOST-SUFFIX,page.link -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,discordapp.page.link -> 全球加速 (blackmatrix-social-discord)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1773. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,discord-attachments-uploads-prd.storage.googleapis.com -> 全球加速 (blackmatrix-social-discord)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,discord-attachments-uploads-prd.storage.googleapis.com -> 全球加速 (blackmatrix-social-discord)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## google ↔ global-media

### 1774. semantic-overlap / host-inside-host-suffix
- left: `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1775. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,googlevideo.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1776. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## google ↔ china-services

### 1777. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,gmail -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,qingmail.cn -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,qingmail.cn -> direct (blackmatrix-china-services-sina)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1778. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,gmail -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,qingmail.com -> direct (blackmatrix-china-services-sina)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,qingmail.com -> direct (blackmatrix-china-services-sina)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## google ↔ china-direct

### 1779. semantic-overlap / host-inside-host-suffix
- left: `HOST,mtalk.google.com -> direct (blackmatrix-google)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,mtalk.google.com -> direct (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1780. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt1-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt1-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1781. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt2-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt2-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1782. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt3-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt3-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1783. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt4-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt4-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1784. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt5-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt5-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1785. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt6-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt6-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1786. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt7-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt7-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1787. semantic-overlap / host-inside-host-suffix
- left: `HOST,alt8-mtalk.google.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,alt8-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1788. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,mtalk.google.com -> direct (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,mtalk.google.com -> direct (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1789. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt1-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt1-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1790. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt2-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt2-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1791. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt3-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt3-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1792. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt4-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt4-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1793. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt5-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt5-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1794. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt6-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt6-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1795. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt7-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt7-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1796. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST,alt8-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt8-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## google ↔ proxy

### 1797. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,apigee.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,apigee.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,apigee.com -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1798. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,appspot.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,appspot.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,appspot.com -> 谷歌服务 (blackmatrix-google)` (An explicit value-category override applies to this exact conflict.)

### 1799. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,blogger.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,blogger.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,blogger.com -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1800. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,gvt0.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt0.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,gvt0.com -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1801. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,gvt3.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt3.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,gvt3.com -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1802. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,xn--ngstr-lra8j.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,xn--ngstr-lra8j.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,xn--ngstr-lra8j.com -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1803. exact-policy / same-rule-different-policy
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1804. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,go.dev -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,go.dev -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,go.dev -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1805. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,golang.org -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,golang.org -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,golang.org -> 谷歌服务 (blackmatrix-google)` (The configured business-category priority applies to this exact conflict.)

### 1806. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1807. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.offline-maps.gvt1.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,redirector.offline-maps.gvt1.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1808. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.xn--ngstr-lra8j.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,xn--ngstr-lra8j.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,redirector.xn--ngstr-lra8j.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1809. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.gcpcdn.gvt1.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,redirector.gcpcdn.gvt1.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1810. semantic-overlap / host-inside-host-suffix
- left: `HOST,redirector.snap.gvt1.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,redirector.snap.gvt1.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1811. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,go.dev -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,pkg.go.dev -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,pkg.go.dev -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1812. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.gcpcdn.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.gcpcdn.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1813. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1814. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.offline-maps.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.offline-maps.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1815. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,gvt1.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.snap.gvt1.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.snap.gvt1.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1816. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,redirector.xn--ngstr-lra8j.com -> 谷歌服务 (restore-published-google)`
- right: `HOST-SUFFIX,xn--ngstr-lra8j.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.xn--ngstr-lra8j.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1817. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,appspot -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-SUFFIX,appspot.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,appspot -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1818. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,blogspot -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-KEYWORD,.blogspot -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,blogspot -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 1819. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)`
- right: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,google -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. The configured business-category priority provides the first-match order.)

### 1820. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,googlesource -> 谷歌服务 (restore-published-google)`
- right: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,googlesource -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1821. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,apis.google.com -> 谷歌服务 (blackmatrix-gemini)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,apis.google.com -> 谷歌服务 (blackmatrix-gemini)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1822. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,clientservices.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,clientservices.googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1823. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,fonts.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,fonts.googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1824. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,redirector.c.bigcache.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,redirector.c.bigcache.googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1825. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,safebrowsing-cache.google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,safebrowsing-cache.google.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1826. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,safebrowsing.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,safebrowsing.googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1827. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,translate.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,translate.googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1828. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,www.googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,www.googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1829. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,lens.l.google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,lens.l.google.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1830. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,adgoogle.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,adgoogle.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1831. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,avail.googleflights.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,avail.googleflights.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1832. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,blog.google -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,blog.google -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1833. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,clickserver.googleads.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,clickserver.googleads.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1834. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,ggoogle.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ggoogle.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1835. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google-analytics-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-analytics-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1836. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google-analytics.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-analytics.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1837. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google-syndication.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-syndication.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1838. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ad -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ad -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1839. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ae -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ae -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1840. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.al -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.al -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1841. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.am -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.am -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1842. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.as -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.as -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1843. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.at -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.at -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1844. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.az -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.az -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1845. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ba -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ba -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1846. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.be -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.be -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1847. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.berlin -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.berlin -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1848. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.bf -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.bf -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1849. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.bg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.bg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1850. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.bi -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.bi -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1851. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.bj -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.bj -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1852. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.bs -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.bs -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1853. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.bt -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.bt -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1854. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.by -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.by -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1855. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ca -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ca -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1856. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cat -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cat -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1857. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cd -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cd -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1858. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cf -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cf -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1859. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1860. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ch -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ch -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1861. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ci -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ci -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1862. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cl -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cl -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1863. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1864. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1865. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ao -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ao -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1866. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.bw -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.bw -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1867. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ck -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ck -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1868. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.cr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.cr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1869. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.id -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.id -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1870. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.il -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.il -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1871. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.in -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.in -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1872. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.jp -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.jp -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1873. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ke -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ke -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1874. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.kr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.kr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1875. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ls -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ls -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1876. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ma -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ma -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1877. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.mz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.mz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1878. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.nz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.nz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1879. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.th -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.th -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1880. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.tz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.tz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1881. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ug -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ug -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1882. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.uk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.uk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1883. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.uz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.uz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1884. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.ve -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.ve -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1885. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.vi -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.vi -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1886. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.za -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.za -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1887. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.zm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.zm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1888. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co.zw -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co.zw -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1889. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1890. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.af -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.af -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1891. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ag -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ag -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1892. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ai -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ai -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1893. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ar -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ar -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1894. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.au -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.au -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1895. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.bd -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.bd -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1896. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.bh -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.bh -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1897. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.bn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.bn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1898. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.bo -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.bo -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1899. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.br -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.br -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1900. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.bz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.bz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1901. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.co -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.co -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1902. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.cu -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.cu -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1903. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.cy -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.cy -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1904. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.do -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.do -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1905. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ec -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ec -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1906. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.eg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.eg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1907. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.et -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.et -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1908. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.fj -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.fj -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1909. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.gh -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.gh -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1910. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.gi -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.gi -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1911. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.gt -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.gt -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1912. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.hk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.hk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1913. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.jm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.jm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1914. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.kh -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.kh -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1915. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.kw -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.kw -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1916. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.lb -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.lb -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1917. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ly -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ly -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1918. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.mm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.mm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1919. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.mt -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.mt -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1920. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.mx -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.mx -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1921. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.my -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.my -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1922. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.na -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.na -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1923. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ng -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ng -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1924. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ni -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ni -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1925. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.np -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.np -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1926. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.om -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.om -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1927. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.pa -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.pa -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1928. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.pe -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.pe -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1929. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.pg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.pg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1930. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ph -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ph -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1931. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.pk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.pk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1932. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.pr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.pr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1933. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.py -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.py -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1934. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.qa -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.qa -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1935. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.sa -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.sa -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1936. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.sb -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.sb -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1937. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.sg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.sg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1938. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.sl -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.sl -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1939. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.sv -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.sv -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1940. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.tj -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.tj -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1941. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.tr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.tr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1942. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.tw -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.tw -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1943. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.ua -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.ua -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1944. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.uy -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.uy -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1945. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.vc -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.vc -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1946. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.com.vn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.com.vn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1947. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cv -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cv -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1948. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.cz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.cz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1949. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.de -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.de -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1950. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.dev -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.dev -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1951. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.dj -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.dj -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1952. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.dk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.dk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1953. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.dm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.dm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1954. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.dz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.dz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1955. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ee -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ee -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1956. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.es -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.es -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1957. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.fi -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.fi -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1958. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.fm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.fm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1959. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.fr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.fr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1960. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ga -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ga -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1961. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ge -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ge -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1962. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.gg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.gg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1963. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.gl -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.gl -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1964. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.gm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.gm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1965. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.gr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.gr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1966. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.gy -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.gy -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1967. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.hn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.hn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1968. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.hr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.hr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1969. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ht -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ht -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1970. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.hu -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.hu -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1971. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ie -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ie -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1972. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.im -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.im -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1973. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.iq -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.iq -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1974. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.is -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.is -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1975. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.it -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.it -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1976. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.je -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.je -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1977. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.jo -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.jo -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1978. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.kg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.kg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1979. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ki -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ki -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1980. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.kz -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.kz -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1981. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.la -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.la -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1982. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.li -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.li -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1983. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.lk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.lk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1984. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.lt -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.lt -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1985. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.lu -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.lu -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1986. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.lv -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.lv -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1987. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.md -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.md -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1988. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.me -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.me -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1989. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.mg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.mg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1990. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.mk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.mk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1991. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ml -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ml -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1992. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.mn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.mn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1993. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ms -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ms -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1994. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.mu -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.mu -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1995. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.mv -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.mv -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1996. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.mw -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.mw -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1997. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ne -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ne -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1998. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 1999. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.nl -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.nl -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2000. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.no -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.no -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2001. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.nr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.nr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2002. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.nu -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.nu -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2003. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.org -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.org -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2004. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.pl -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.pl -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2005. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.pn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.pn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2006. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ps -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ps -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2007. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.pt -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.pt -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2008. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ro -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ro -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2009. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.rs -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.rs -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2010. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ru -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ru -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2011. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.rw -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.rw -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2012. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.sc -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.sc -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2013. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.se -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.se -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2014. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.sh -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.sh -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2015. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.si -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.si -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2016. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.sk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.sk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2017. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.sm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.sm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2018. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.sn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.sn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2019. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.so -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.so -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2020. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.sr -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.sr -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2021. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.st -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.st -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2022. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.td -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.td -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2023. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.tg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.tg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2024. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.tl -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.tl -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2025. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.tm -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.tm -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2026. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.tn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.tn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2027. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.to -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.to -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2028. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.tt -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.tt -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2029. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ventures -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ventures -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2030. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.vg -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.vg -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2031. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.vu -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.vu -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2032. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.ws -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.ws -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2033. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleacquisitionmigration.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleacquisitionmigration.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2034. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleadapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2035. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleadservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadservices-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2036. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleadservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadservices.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2037. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleanalytics.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleanalytics.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2038. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleapis-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleapis-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2039. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleapis.cn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleapis.cn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2040. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleapis.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2041. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleapps-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleapps-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2042. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleapps.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleapps.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2043. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlearth.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlearth.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2044. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleblog.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleblog.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2045. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlebot.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlebot.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2046. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlecapital.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlecapital.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2047. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlecert.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlecert.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2048. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlecnapps.cn -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlecnapps.cn -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2049. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlecode.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlecode.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2050. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlecommerce.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlecommerce.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2051. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlecompare.co.uk -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlecompare.co.uk -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2052. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googledanmark.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googledanmark.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2053. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googledomains.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googledomains.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2054. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlee.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlee.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2055. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleearth.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleearth.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2056. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlefiber.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlefiber.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2057. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlefiber.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlefiber.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2058. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlefinland.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlefinland.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2059. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleflights-cn.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleflights-cn.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2060. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlemail.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlemail.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2061. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlemaps.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlemaps.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2062. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlemashups.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlemashups.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2063. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleoptimize-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleoptimize-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2064. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleoptimize.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleoptimize.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2065. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlepagecreator.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlepagecreator.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2066. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlephotos.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlephotos.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2067. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleplay.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleplay.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2068. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleplus.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleplus.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2069. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlescholar.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlescholar.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2070. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlesource.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesource.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2071. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlestore.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlestore.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2072. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlesverige.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesverige.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2073. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlesyndication-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesyndication-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2074. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlesyndication.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlesyndication.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2075. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletagmanager-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagmanager-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2076. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletagmanager.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagmanager.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2077. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletagservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagservices-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2078. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletagservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletagservices.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2079. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletraveladservices-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2080. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googletraveladservices.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googletraveladservices.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2081. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlevads-cn.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlevads-cn.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2082. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleventures.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleventures.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2083. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,igoogle.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,igoogle.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2084. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,qpx.googleflights.net -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,qpx.googleflights.net -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2085. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,registry.google -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,registry.google -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2086. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,thegooglestore.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,thegooglestore.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2087. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,thinkwithgoogle.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,thinkwithgoogle.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2088. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,withgoogle.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,withgoogle.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2089. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googledrive.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googledrive.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2090. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleusercontent.com -> 谷歌服务 (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleusercontent.com -> 谷歌服务 (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2091. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,earth-pa.clients6.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,earth-pa.clients6.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2092. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,earth.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,earth.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2093. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,kh.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,kh.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2094. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2095. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2096. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm0.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm0.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2097. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm0.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm0.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2098. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm1.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm1.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2099. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm1.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm1.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2100. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm2.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm2.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2101. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm2.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm2.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2102. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm3.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm3.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2103. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khm3.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khm3.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2104. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khmdb.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khmdb.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2105. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,khmdb.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,khmdb.googleapis.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2106. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,mw1.google.com -> 谷歌服务 (blackmatrix-google-earth)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mw1.google.com -> 谷歌服务 (blackmatrix-google-earth)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2107. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,docs.google.com -> 谷歌服务 (custom-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,docs.google.com -> 谷歌服务 (custom-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2108. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,drive.google.com -> 谷歌服务 (custom-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,drive.google.com -> 谷歌服务 (custom-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2109. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,google-ohttp-relay-safebrowsing.fastly-edge.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,google-ohttp-relay-safebrowsing.fastly-edge.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2110. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebasedynamiclinks-ipv4.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebasedynamiclinks-ipv4.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2111. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebasedynamiclinks-ipv6.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebasedynamiclinks-ipv6.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2112. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseperusertopics-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseperusertopics-pa.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2113. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseappdistribution.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseappdistribution.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2114. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseinappmessaging.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseinappmessaging.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2115. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,crashlyticsreports-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,crashlyticsreports-pa.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2116. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseinstallations.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseinstallations.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2117. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,performanceparameters.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,performanceparameters.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2118. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebasedynamiclinks.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebasedynamiclinks.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2119. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseremoteconfig.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseremoteconfig.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2120. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseapptesters.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseapptesters.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2121. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaselogging-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaselogging-pa.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2122. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,ssl-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,ssl-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2123. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,www-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,www-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2124. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,www-googletagmanager.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,www-googletagmanager.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2125. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,cache-management-prod.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,cache-management-prod.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2126. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,pagead-googlehosted.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,pagead-googlehosted.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2127. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaseappcheck.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaseappcheck.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2128. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,preprod-publicca.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,preprod-publicca.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2129. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,download.tensorflow.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,download.tensorflow.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2130. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebaselogging.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebaselogging.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2131. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.googleusercontent.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.googleusercontent.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2132. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,c.android.clients.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,c.android.clients.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2133. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,redirector.c.chat.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,redirector.c.chat.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2134. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,redirector.c.mail.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,redirector.c.mail.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2135. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,redirector.c.pack.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,redirector.c.pack.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2136. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,redirector.c.play.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,redirector.c.play.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2137. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,clickserver.googleads.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,clickserver.googleads.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2138. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,gstaticadssl.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,gstaticadssl.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2139. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,android.googlesource.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,android.googlesource.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2140. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2141. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,download.mlcc.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,download.mlcc.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2142. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,fontfiles.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,fontfiles.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2143. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googlesyndication-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googlesyndication-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2144. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googletagservices-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googletagservices-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2145. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,mtalk-staging.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,mtalk-staging.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2146. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,avail.googleflights.net -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,avail.googleflights.net -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2147. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,firebase.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,firebase.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2148. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,google-analytics-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,google-analytics-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2149. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleadservices-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleadservices-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2150. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googletagmanager-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googletagmanager-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2151. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,publicca.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,publicca.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2152. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,cache.pack.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,cache.pack.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2153. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleoptimize-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleoptimize-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2154. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googlesyndication.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googlesyndication.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2155. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googletagservices.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googletagservices.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2156. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,imasdk.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,imasdk.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2157. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,pki-goog.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,pki-goog.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2158. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,qpx.googleflights.net -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,qpx.googleflights.net -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2159. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.ar -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.ar -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2160. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.au -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.au -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2161. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.bo -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.bo -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2162. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.br -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.br -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2163. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.co -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.co -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2164. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.cu -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.cu -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2165. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.do -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.do -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2166. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.ec -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.ec -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2167. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.eg -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.eg -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2168. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.gt -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.gt -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2169. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.hk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.hk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2170. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.ly -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.ly -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2171. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.mx -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.mx -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2172. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.my -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.my -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2173. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.ni -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.ni -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2174. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.pa -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.pa -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2175. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.pe -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.pe -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2176. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.ph -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.ph -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2177. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.pk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.pk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2178. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.pr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.pr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2179. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.py -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.py -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2180. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.sg -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.sg -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2181. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.sv -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.sv -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2182. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.tr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.tr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2183. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.tw -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.tw -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2184. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.ua -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.ua -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2185. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.uy -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.uy -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2186. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com.vn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com.vn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2187. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,adservice.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,adservice.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2188. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,analytics.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,analytics.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2189. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,google-analytics.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,google-analytics.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2190. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleadservices.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleadservices.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2191. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleflights-cn.net -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleflights-cn.net -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2192. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googletagmanager.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googletagmanager.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2193. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,mtalk-dev.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,mtalk-dev.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2194. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.cr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.cr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2195. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.id -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.id -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2196. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.il -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.il -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2197. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.in -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.in -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2198. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.jp -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.jp -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2199. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.kr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.kr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2200. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.nz -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.nz -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2201. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.th -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.th -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2202. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.uk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.uk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2203. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.ve -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.ve -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2204. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.co.za -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.co.za -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2205. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2206. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,clients1.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,clients1.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2207. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleanalytics.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleanalytics.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2208. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,wear.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,wear.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2209. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleoptimize.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleoptimize.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2210. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.cat -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.cat -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2211. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2212. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,tac.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,tac.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2213. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleapis-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleapis-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2214. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googleapps-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googleapps-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2215. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,googlevads-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,googlevads-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2216. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,mtalk4.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,mtalk4.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2217. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.ae -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.ae -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2218. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.at -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.at -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2219. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.be -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.be -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2220. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.bg -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.bg -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2221. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.ca -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.ca -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2222. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.ch -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.ch -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2223. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.cl -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.cl -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2224. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.cn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.cn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2225. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.cz -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.cz -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2226. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.de -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.de -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2227. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.dk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.dk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2228. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.es -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.es -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2229. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.fi -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.fi -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2230. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.fr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.fr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2231. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.gr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.gr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2232. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.hn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.hn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2233. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.hr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.hr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2234. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.hu -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.hu -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2235. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.is -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.is -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2236. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.it -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.it -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2237. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.li -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.li -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2238. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.lt -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.lt -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2239. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.lu -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.lu -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2240. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.lv -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.lv -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2241. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.nl -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.nl -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2242. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.no -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.no -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2243. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.pl -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.pl -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2244. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.pt -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.pt -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2245. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.ro -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.ro -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2246. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.ru -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.ru -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2247. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.se -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.se -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2248. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.si -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.si -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2249. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,scholar.google.sk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,scholar.google.sk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2250. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,tools.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,tools.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2251. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,pki.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST,pki.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2252. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,c.android.clients.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,c.android.clients.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2253. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.c.chat.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.c.chat.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2254. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.c.mail.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.c.mail.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2255. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.c.pack.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.c.pack.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2256. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,redirector.c.play.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,redirector.c.play.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2257. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,ssl-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,ssl-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2258. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,www-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,www-google-analytics.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2259. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,www-googletagmanager.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,www-googletagmanager.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2260. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,pagead-googlehosted.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,pagead-googlehosted.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2261. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,download.tensorflow.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,download.tensorflow.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2262. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleadapis.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleadapis.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2263. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,gstaticadssl.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,gstaticadssl.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2264. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dg-meta.video.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2265. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,download.mlcc.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,download.mlcc.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2266. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,partnerad.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,partnerad.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2267. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,cache.pack.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cache.pack.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2268. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,pki-goog.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,pki-goog.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2269. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.ar -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.ar -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2270. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.au -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.au -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2271. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.bo -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.bo -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2272. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.br -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.br -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2273. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.co -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.co -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2274. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.cu -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.cu -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2275. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.do -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.do -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2276. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.ec -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.ec -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2277. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.eg -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.eg -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2278. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.gt -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.gt -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2279. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.hk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.hk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2280. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.ly -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.ly -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2281. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.mx -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.mx -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2282. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.my -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.my -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2283. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.ni -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.ni -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2284. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.pa -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.pa -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2285. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.pe -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.pe -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2286. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.ph -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.ph -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2287. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.pk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.pk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2288. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.pr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.pr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2289. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.py -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.py -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2290. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.sg -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.sg -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2291. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.sv -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.sv -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2292. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.tr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.tr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2293. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.tw -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.tw -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2294. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.ua -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.ua -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2295. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.uy -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.uy -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2296. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com.vn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com.vn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2297. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.cr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.cr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2298. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.id -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.id -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2299. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.il -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.il -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2300. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.in -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.in -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2301. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.jp -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.jp -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2302. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.kr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.kr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2303. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.nz -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.nz -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2304. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.th -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.th -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2305. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.uk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.uk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2306. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.ve -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.ve -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2307. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.co.za -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.co.za -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2308. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2309. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,pagead.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,pagead.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2310. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,tools.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tools.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2311. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,dl.l.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dl.l.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2312. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,crashlyticsreports-pa.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,crashlyticsreports-pa.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2313. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,performanceparameters.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,performanceparameters.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2314. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,cache-management-prod.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cache-management-prod.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2315. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,play-games.googleusercontent.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,play-games.googleusercontent.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2316. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,blogger.googleusercontent.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,blogger.googleusercontent.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2317. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,clientservices.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,clientservices.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2318. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,play-lh.googleusercontent.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,play-lh.googleusercontent.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2319. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,safebrowsing-cache.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,safebrowsing-cache.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2320. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,marketingplatform.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,marketingplatform.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2321. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,safebrowsing.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,safebrowsing.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2322. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,analytics-alv.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,analytics-alv.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2323. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,fontfiles.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,fontfiles.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2324. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,play-fe.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,play-fe.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2325. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,services.googleapis.cn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,services.googleapis.cn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2326. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,imasdk.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,imasdk.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2327. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,update.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,update.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2328. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,adservice.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,adservice.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2329. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,fonts.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,fonts.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2330. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,mobileads.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mobileads.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2331. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,firebase.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,firebase.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2332. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,mail-ads.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mail-ads.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2333. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,play.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,play.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2334. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,wear.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,wear.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2335. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,fcmatch.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,fcmatch.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2336. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.cat -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.cat -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2337. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2338. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,tac.googleapis.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tac.googleapis.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2339. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.ae -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.ae -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2340. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.at -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.at -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2341. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.be -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.be -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2342. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.bg -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.bg -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2343. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.ca -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.ca -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2344. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.ch -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.ch -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2345. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.cl -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.cl -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2346. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.cn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.cn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2347. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.cz -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.cz -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2348. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.de -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.de -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2349. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.dk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.dk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2350. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.es -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.es -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2351. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.fi -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.fi -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2352. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.fr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.fr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2353. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.gr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.gr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2354. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.hn -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.hn -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2355. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.hr -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.hr -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2356. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.hu -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.hu -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2357. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.is -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.is -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2358. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.it -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.it -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2359. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.li -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.li -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2360. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.lt -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.lt -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2361. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.lu -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.lu -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2362. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.lv -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.lv -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2363. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.nl -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.nl -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2364. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.no -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.no -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2365. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.pl -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.pl -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2366. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.pt -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.pt -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2367. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.ro -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.ro -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2368. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.ru -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.ru -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2369. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.se -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.se -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2370. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.si -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.si -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2371. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,scholar.google.sk -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,scholar.google.sk -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2372. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,tools.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,tools.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2373. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,play.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,play.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2374. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,dl.google.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dl.google.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2375. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,adtrafficquality.google -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,adtrafficquality.google -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2376. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google-access.net -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google-access.net -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2377. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleads-cn.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleads-cn.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2378. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googleads.com -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googleads.com -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2379. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlezip.net -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlezip.net -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2380. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,google.co -> 谷歌服务 (restore-published-google)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,google.co -> 谷歌服务 (restore-published-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## game-download ↔ microsoft

### 2381. semantic-overlap / host-inside-host-suffix
- left: `HOST,assets1.xboxlive.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,assets1.xboxlive.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2382. semantic-overlap / host-inside-host-suffix
- left: `HOST,assets2.xboxlive.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,assets2.xboxlive.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2383. semantic-overlap / host-inside-host-suffix
- left: `HOST,assets1.xboxlive.cn -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.cn -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,assets1.xboxlive.cn -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2384. semantic-overlap / host-inside-host-suffix
- left: `HOST,assets2.xboxlive.cn -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.cn -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,assets2.xboxlive.cn -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2385. semantic-overlap / host-inside-host-suffix
- left: `HOST,d1.xboxlive.cn -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.cn -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,d1.xboxlive.cn -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2386. semantic-overlap / host-inside-host-suffix
- left: `HOST,d2.xboxlive.cn -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.cn -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,d2.xboxlive.cn -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2387. semantic-overlap / host-inside-host-suffix
- left: `HOST,xvcf1.xboxlive.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,xvcf1.xboxlive.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2388. semantic-overlap / host-inside-host-suffix
- left: `HOST,xvcf2.xboxlive.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xboxlive.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,xvcf2.xboxlive.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2389. semantic-overlap / host-inside-host-suffix
- left: `HOST,download.xbox.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,xbox.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,download.xbox.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## game-download ↔ game-store

### 2390. semantic-overlap / host-inside-host-suffix
- left: `HOST,client-update.steamstatic.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,steamstatic.com -> 游戏商店 (custom-game-store)`
- decision: `ordered-overlap` -> `HOST,client-update.steamstatic.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2391. semantic-overlap / host-inside-host-suffix
- left: `HOST,client-update.fastly.steamstatic.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,steamstatic.com -> 游戏商店 (custom-game-store)`
- decision: `ordered-overlap` -> `HOST,client-update.fastly.steamstatic.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2392. semantic-overlap / host-inside-host-suffix
- left: `HOST,client-update.akamai.steamstatic.com -> 游戏下载 (custom-game-download)`
- right: `HOST-SUFFIX,steamstatic.com -> 游戏商店 (custom-game-store)`
- decision: `ordered-overlap` -> `HOST,client-update.akamai.steamstatic.com -> 游戏下载 (custom-game-download)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## game-download ↔ china-direct

### 2393. exact-policy / same-rule-different-policy
- left: `HOST,origin-a.akamaihd.net -> 游戏下载 (custom-game-download)`
- right: `HOST,origin-a.akamaihd.net -> direct (blackmatrix-direct)`
- decision: `prefer-category` -> `HOST,origin-a.akamaihd.net -> 游戏下载 (custom-game-download)` (The configured business-category priority applies to this exact conflict.)

## game-download ↔ proxy

### 2394. exact-policy / same-rule-different-policy
- left: `HOST,assets1.xboxlive.com -> 游戏下载 (custom-game-download)`
- right: `HOST,assets1.xboxlive.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,assets1.xboxlive.com -> 游戏下载 (custom-game-download)` (An explicit value-category override applies to this exact conflict.)

### 2395. exact-policy / same-rule-different-policy
- left: `HOST,assets2.xboxlive.com -> 游戏下载 (custom-game-download)`
- right: `HOST,assets2.xboxlive.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST,assets2.xboxlive.com -> 游戏下载 (custom-game-download)` (An explicit value-category override applies to this exact conflict.)

## microsoft-download ↔ microsoft

### 2396. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,dl.delivery.mp.microsoft.com -> 微软下载 (custom-microsoft-download)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dl.delivery.mp.microsoft.com -> 微软下载 (custom-microsoft-download)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 2397. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,dl.delivery.mp.microsoft.com -> 微软下载 (custom-microsoft-download)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dl.delivery.mp.microsoft.com -> 微软下载 (custom-microsoft-download)` (Both rules are retained. An explicit value-category override provides the first-match order.)

## microsoft ↔ global-media

### 2398. semantic-overlap / host-inside-host-suffix
- left: `HOST,tvbtracking.azurewebsites.net -> 国际媒体 (blackmatrix-global-media-tvb)`
- right: `HOST-SUFFIX,azurewebsites.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,tvbtracking.azurewebsites.net -> 国际媒体 (blackmatrix-global-media-tvb)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## microsoft ↔ china-direct

### 2399. semantic-overlap / host-inside-host-suffix
- left: `HOST,cn.windowssearch.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,cn.windowssearch.com -> direct (custom-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cn.windowssearch.com -> direct (custom-china-direct)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 2400. semantic-overlap / host-inside-host-suffix
- left: `HOST,sdx.microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,sdx.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,sdx.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. An explicit value-category override provides the first-match order.)

### 2401. semantic-overlap / host-inside-host-suffix
- left: `HOST,res-1.cdn.office.net -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,office.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,res-1.cdn.office.net -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2402. semantic-overlap / host-inside-host-suffix
- left: `HOST,res-2.cdn.office.net -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,office.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,res-2.cdn.office.net -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2403. semantic-overlap / host-inside-host-suffix
- left: `HOST,res-h3.public.cdn.office.net -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,office.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,res-h3.public.cdn.office.net -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2404. semantic-overlap / host-inside-host-suffix
- left: `HOST,res.cdn.office.net -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,office.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,res.cdn.office.net -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2405. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,azuremigrate.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azuremigrate.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2406. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,azuremigratetest.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azuremigratetest.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2407. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,azurestackhub.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azurestackhub.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2408. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,azurestackhubuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azurestackhubuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2409. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,b.c2r.ts.cdn.office.net -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,office.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,b.c2r.ts.cdn.office.net -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2410. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,cbdstest.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cbdstest.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2411. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,cn.windowssearch.com -> direct (custom-china-direct)`
- right: `HOST-SUFFIX,windowssearch.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cn.windowssearch.com -> direct (custom-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2412. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,collaborate.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,collaborate.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2413. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,collaborateppe.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,collaborateppe.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2414. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,dreamspark.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dreamspark.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2415. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,dreamsparkuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dreamsparkuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2416. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,f.c2r.ts.cdn.office.net -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,office.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,f.c2r.ts.cdn.office.net -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2417. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,itacademy.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,itacademy.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2418. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,itacademyuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,itacademyuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2419. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,lex.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,lex.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2420. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,lexuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,lexuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2421. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,mbs.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mbs.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2422. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mpnbenefits.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mpnbenefits.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2423. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2424. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2425. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msdn.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,msdn.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2426. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msdprod-ad.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,msdprod-ad.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2427. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msproduct.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,msproduct.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2428. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,myvs.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,myvs.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2429. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,oemsoc.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,oemsoc.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2430. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,oemsocuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,oemsocuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2431. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officemkt.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,officemkt.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2432. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officemktuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,officemktuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2433. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,osrelease.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,osrelease.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2434. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,rsm.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,rsm.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2435. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,sdx.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,sdx.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2436. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,software.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,software.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2437. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,storecorefulfillment.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,storecorefulfillment.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2438. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,storeedge.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,storeedge.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2439. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,surface.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,surface.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2440. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,surface.downloads.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,surface.downloads.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2441. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,vlportal.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,vlportal.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2442. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,volic.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,volic.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2443. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,vscode.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,vscode.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2444. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,vz.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,vz.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2445. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,windbg.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,windbg.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2446. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,azuremigrate.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azuremigrate.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2447. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,azuremigratetest.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azuremigratetest.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2448. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,azurestackhub.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azurestackhub.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2449. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,azurestackhubuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,azurestackhubuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2450. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,cbdstest.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,cbdstest.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2451. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,collaborate.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,collaborate.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2452. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,collaborateppe.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,collaborateppe.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2453. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,dreamspark.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dreamspark.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2454. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,dreamsparkuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,dreamsparkuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2455. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,itacademy.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,itacademy.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2456. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,itacademyuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,itacademyuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2457. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,lex.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,lex.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2458. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,lexuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,lexuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2459. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mbs.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mbs.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2460. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mpnbenefits.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mpnbenefits.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2461. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2462. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2463. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msdn.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,msdn.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2464. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msdprod-ad.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,msdprod-ad.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2465. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msproduct.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,msproduct.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2466. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,myvs.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,myvs.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2467. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,oemsoc.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,oemsoc.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2468. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,oemsocuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,oemsocuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2469. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officemkt.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,officemkt.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2470. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,officemktuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,officemktuat.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2471. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,osrelease.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,osrelease.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2472. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,rsm.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,rsm.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2473. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,sdx.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,sdx.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2474. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,software.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,software.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2475. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,storecorefulfillment.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,storecorefulfillment.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2476. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,storeedge.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,storeedge.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2477. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,surface.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,surface.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2478. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,surface.downloads.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,surface.downloads.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2479. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,vlportal.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,vlportal.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2480. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,volic.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,volic.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2481. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,vscode.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,vscode.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2482. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,vz.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,vz.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2483. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,windbg.download.prss.microsoft.com -> direct (restore-direct-china-direct)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,windbg.download.prss.microsoft.com -> direct (restore-direct-china-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## microsoft ↔ proxy

### 2484. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,aka.ms -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,aka.ms -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,aka.ms -> 微软服务 (blackmatrix-microsoft)` (The configured business-category priority applies to this exact conflict.)

### 2485. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,onedrive.live.com -> 微软服务 (blackmatrix-onedrive)`
- right: `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,onedrive.live.com -> 微软服务 (blackmatrix-onedrive)` (The configured business-category priority applies to this exact conflict.)

### 2486. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,bing.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,bing.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,bing.com -> 微软服务 (blackmatrix-microsoft)` (The configured business-category priority applies to this exact conflict.)

### 2487. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,msn.com -> 微软服务 (blackmatrix-microsoft)` (The configured business-category priority applies to this exact conflict.)

### 2488. semantic-overlap / host-inside-host-suffix
- left: `HOST,copilot.microsoft.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,microsoft.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,copilot.microsoft.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2489. semantic-overlap / host-inside-host-suffix
- left: `HOST,assets1.xboxlive.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,xboxlive.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,assets1.xboxlive.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2490. semantic-overlap / host-inside-host-suffix
- left: `HOST,assets2.xboxlive.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,xboxlive.com -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,assets2.xboxlive.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2491. semantic-overlap / host-inside-host-suffix
- left: `HOST,bj1.api.bing.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,bing.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,bj1.api.bing.com -> 微软服务 (blackmatrix-microsoft)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2492. semantic-overlap / host-inside-host-suffix
- left: `HOST,emoi-cncdn.bing.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,bing.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,emoi-cncdn.bing.com -> 微软服务 (blackmatrix-microsoft)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2493. semantic-overlap / host-inside-host-suffix
- left: `HOST,az416426.vo.msecnd.net -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,msecnd.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,az416426.vo.msecnd.net -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2494. semantic-overlap / host-inside-host-suffix
- left: `HOST,az668014.vo.msecnd.net -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,msecnd.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST,az668014.vo.msecnd.net -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2495. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,live.com -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2496. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,msn.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,storage.msn.com -> 微软服务 (blackmatrix-onedrive)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,storage.msn.com -> 微软服务 (blackmatrix-onedrive)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2497. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,streaming.mediaservices.windows.net -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,windows.net -> 微软服务 (blackmatrix-microsoft)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,streaming.mediaservices.windows.net -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2498. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,microsoft -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST,copilot.microsoft.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,copilot.microsoft.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2499. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,onedrive -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2500. semantic-overlap / host-wildcard-overlap
- left: `HOST-WILDCARD,onedrive.* -> 微软服务 (blackmatrix-microsoft)`
- right: `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,onedrive.live.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## china-media ↔ global-media

### 2501. exact-policy / same-rule-different-policy
- left: `HOST,cache.video.iqiyi.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,cache.video.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- decision: `prefer-category` -> `HOST,cache.video.iqiyi.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2502. exact-policy / same-rule-different-policy
- left: `HOST,api.biliapi.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,api.biliapi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,api.biliapi.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2503. exact-policy / same-rule-different-policy
- left: `HOST,api.biliapi.net -> 港台番剧 (rulego-china-media)`
- right: `HOST,api.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,api.biliapi.net -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2504. exact-policy / same-rule-different-policy
- left: `HOST,api.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,api.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,api.bilibili.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2505. exact-policy / same-rule-different-policy
- left: `HOST,app.biliapi.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,app.biliapi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,app.biliapi.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2506. exact-policy / same-rule-different-policy
- left: `HOST,app.biliapi.net -> 港台番剧 (rulego-china-media)`
- right: `HOST,app.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,app.biliapi.net -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2507. exact-policy / same-rule-different-policy
- left: `HOST,app.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,app.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,app.bilibili.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2508. exact-policy / same-rule-different-policy
- left: `HOST,grpc.biliapi.net -> 港台番剧 (rulego-china-media)`
- right: `HOST,grpc.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,grpc.biliapi.net -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2509. exact-policy / same-rule-different-policy
- left: `HOST,m.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,m.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,m.bilibili.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2510. exact-policy / same-rule-different-policy
- left: `HOST,mobileso.bz.mgtv.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,mobileso.bz.mgtv.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,mobileso.bz.mgtv.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2511. exact-policy / same-rule-different-policy
- left: `HOST,upos-hz-mirrorakam.akamaized.net -> 港台番剧 (rulego-china-media)`
- right: `HOST,upos-hz-mirrorakam.akamaized.net -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,upos-hz-mirrorakam.akamaized.net -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2512. exact-policy / same-rule-different-policy
- left: `HOST,www.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST,www.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST,www.bilibili.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2513. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,api.mgtv.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,api.mgtv.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST-SUFFIX,api.mgtv.com -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2514. exact-policy / same-rule-different-policy
- left: `HOST-KEYWORD,cn-hk-eq-bcache- -> 港台番剧 (rulego-china-media)`
- right: `HOST-KEYWORD,cn-hk-eq-bcache- -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `HOST-KEYWORD,cn-hk-eq-bcache- -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2515. exact-policy / same-rule-different-policy
- left: `IP-CIDR,116.211.202.206/32 -> 港台番剧 (rulego-china-media)`
- right: `IP-CIDR,116.211.202.206/32 -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `IP-CIDR,116.211.202.206/32 -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2516. exact-policy / same-rule-different-policy
- left: `IP-CIDR,116.211.202.216/32 -> 港台番剧 (rulego-china-media)`
- right: `IP-CIDR,116.211.202.216/32 -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `prefer-category` -> `IP-CIDR,116.211.202.216/32 -> 港台番剧 (rulego-china-media)` (The configured business-category priority applies to this exact conflict.)

### 2517. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,cn-hk-eq-bcache- -> 港台番剧 (rulego-china-media)`
- right: `HOST-KEYWORD,cn-hk-eq-bcache- -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `ordered-overlap` -> `HOST-KEYWORD,cn-hk-eq-bcache- -> 港台番剧 (rulego-china-media)` (Both rules are retained. The configured business-category priority provides the first-match order.)

## china-media ↔ china-streaming

### 2518. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.biliapi.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,biliapi.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,api.biliapi.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2519. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.biliapi.net -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,api.biliapi.net -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2520. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,api.bilibili.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2521. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.biliapi.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,biliapi.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,app.biliapi.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2522. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.biliapi.net -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,app.biliapi.net -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2523. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,app.bilibili.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2524. semantic-overlap / host-inside-host-suffix
- left: `HOST,grpc.biliapi.net -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,grpc.biliapi.net -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2525. semantic-overlap / host-inside-host-suffix
- left: `HOST,m.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,m.bilibili.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2526. semantic-overlap / host-inside-host-suffix
- left: `HOST,upos-hz-mirrorakam.akamaized.net -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,upos-hz-mirrorakam.akamaized.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,upos-hz-mirrorakam.akamaized.net -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2527. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.bilibili.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,www.bilibili.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2528. semantic-overlap / host-inside-host-suffix
- left: `HOST,cache.video.iqiyi.com -> 港台番剧 (rulego-china-media)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,cache.video.iqiyi.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2529. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,cache.video.iqiyi.com -> 港台番剧 (rulego-china-media)`
- decision: `ordered-overlap` -> `HOST,cache.video.iqiyi.com -> 港台番剧 (rulego-china-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## global-media ↔ china-streaming

### 2530. exact-policy / same-rule-different-policy
- left: `HOST,p-bstarstatic.akamaized.net -> 国际媒体 (rulego-global-media)`
- right: `HOST,p-bstarstatic.akamaized.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `prefer-category` -> `HOST,p-bstarstatic.akamaized.net -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2531. exact-policy / same-rule-different-policy
- left: `HOST,p.bstarstatic.com -> 国际媒体 (rulego-global-media)`
- right: `HOST,p.bstarstatic.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `prefer-category` -> `HOST,p.bstarstatic.com -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2532. exact-policy / same-rule-different-policy
- left: `HOST,upos-bstar-mirrorakam.akamaized.net -> 国际媒体 (rulego-global-media)`
- right: `HOST,upos-bstar-mirrorakam.akamaized.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `prefer-category` -> `HOST,upos-bstar-mirrorakam.akamaized.net -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2533. exact-policy / same-rule-different-policy
- left: `HOST,upos-bstar1-mirrorakam.akamaized.net -> 国际媒体 (rulego-global-media)`
- right: `HOST,upos-bstar1-mirrorakam.akamaized.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `prefer-category` -> `HOST,upos-bstar1-mirrorakam.akamaized.net -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2534. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,bilibili.tv -> 国际媒体 (custom-global-media)`
- right: `HOST-SUFFIX,bilibili.tv -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `prefer-category` -> `HOST-SUFFIX,bilibili.tv -> 国际媒体 (custom-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2535. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,biliintl.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,biliintl.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `prefer-category` -> `HOST-SUFFIX,biliintl.com -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2536. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,iq.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,iq.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `HOST-SUFFIX,iq.com -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2537. exact-policy / same-rule-different-policy
- left: `IP-CIDR,103.44.56.0/22 -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `IP-CIDR,103.44.56.0/22 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,103.44.56.0/22 -> 国际媒体 (blackmatrix-global-media-asian)` (The configured business-category priority applies to this exact conflict.)

### 2538. exact-policy / same-rule-different-policy
- left: `IP-CIDR,103.5.34.153/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,103.5.34.153/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,103.5.34.153/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2539. exact-policy / same-rule-different-policy
- left: `IP-CIDR,104.109.129.153/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,104.109.129.153/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,104.109.129.153/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2540. exact-policy / same-rule-different-policy
- left: `IP-CIDR,110.238.107.47/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,110.238.107.47/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,110.238.107.47/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2541. exact-policy / same-rule-different-policy
- left: `IP-CIDR,118.26.120.0/24 -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `IP-CIDR,118.26.120.0/24 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,118.26.120.0/24 -> 国际媒体 (blackmatrix-global-media-asian)` (The configured business-category priority applies to this exact conflict.)

### 2542. exact-policy / same-rule-different-policy
- left: `IP-CIDR,118.26.32.0/23 -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `IP-CIDR,118.26.32.0/23 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,118.26.32.0/23 -> 国际媒体 (blackmatrix-global-media-asian)` (The configured business-category priority applies to this exact conflict.)

### 2543. exact-policy / same-rule-different-policy
- left: `IP-CIDR,203.211.4.169/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,203.211.4.169/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,203.211.4.169/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2544. exact-policy / same-rule-different-policy
- left: `IP-CIDR,203.211.4.193/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,203.211.4.193/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,203.211.4.193/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2545. exact-policy / same-rule-different-policy
- left: `IP-CIDR,203.74.95.131/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,203.74.95.131/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,203.74.95.131/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2546. exact-policy / same-rule-different-policy
- left: `IP-CIDR,203.74.95.139/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,203.74.95.139/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,203.74.95.139/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2547. exact-policy / same-rule-different-policy
- left: `IP-CIDR,203.74.95.153/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,203.74.95.153/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,203.74.95.153/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2548. exact-policy / same-rule-different-policy
- left: `IP-CIDR,210.201.32.11/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,210.201.32.11/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,210.201.32.11/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2549. exact-policy / same-rule-different-policy
- left: `IP-CIDR,210.201.32.8/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,210.201.32.8/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,210.201.32.8/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2550. exact-policy / same-rule-different-policy
- left: `IP-CIDR,210.71.227.200/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,210.71.227.200/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,210.71.227.200/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2551. exact-policy / same-rule-different-policy
- left: `IP-CIDR,210.71.227.202/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,210.71.227.202/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,210.71.227.202/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2552. exact-policy / same-rule-different-policy
- left: `IP-CIDR,23.211.15.99/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,23.211.15.99/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,23.211.15.99/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2553. exact-policy / same-rule-different-policy
- left: `IP-CIDR,23.40.241.251/32 -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `IP-CIDR,23.40.241.251/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,23.40.241.251/32 -> 国际媒体 (blackmatrix-global-media-asian)` (The configured business-category priority applies to this exact conflict.)

### 2554. exact-policy / same-rule-different-policy
- left: `IP-CIDR,23.40.242.10/32 -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `IP-CIDR,23.40.242.10/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,23.40.242.10/32 -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (The configured business-category priority applies to this exact conflict.)

### 2555. exact-policy / same-rule-different-policy
- left: `IP-CIDR,23.53.32.88/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,23.53.32.88/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `prefer-category` -> `IP-CIDR,23.53.32.88/32 -> 国际媒体 (rulego-global-media)` (The configured business-category priority applies to this exact conflict.)

### 2556. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.biliapi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,biliapi.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,api.biliapi.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2557. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,api.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2558. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,api.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2559. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.biliapi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,biliapi.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,app.biliapi.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2560. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,app.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2561. semantic-overlap / host-inside-host-suffix
- left: `HOST,app.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,app.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2562. semantic-overlap / host-inside-host-suffix
- left: `HOST,grpc.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,grpc.biliapi.net -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2563. semantic-overlap / host-inside-host-suffix
- left: `HOST,m.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,m.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2564. semantic-overlap / host-inside-host-suffix
- left: `HOST,upos-hz-mirrorakam.akamaized.net -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,upos-hz-mirrorakam.akamaized.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,upos-hz-mirrorakam.akamaized.net -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2565. semantic-overlap / host-inside-host-suffix
- left: `HOST,www.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,bilibili.com -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,www.bilibili.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2566. semantic-overlap / host-inside-host-suffix
- left: `HOST,cache.video.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,cache.video.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2567. semantic-overlap / host-inside-host-suffix
- left: `HOST,apm-misaka.biliapi.net -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,biliapi.net -> direct (blackmatrix-china-streaming-bilibili)`
- decision: `ordered-overlap` -> `HOST,apm-misaka.biliapi.net -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2568. semantic-overlap / host-inside-host-suffix
- left: `HOST,intl.iqiyi.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,intl.iqiyi.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2569. semantic-overlap / host-inside-host-suffix
- left: `HOST,intl-rcd.iqiyi.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,intl-rcd.iqiyi.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2570. semantic-overlap / host-inside-host-suffix
- left: `HOST,intl-subscription.iqiyi.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,intl-subscription.iqiyi.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2571. semantic-overlap / host-inside-host-suffix
- left: `HOST,akmcdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,akmcdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2572. semantic-overlap / host-inside-host-suffix
- left: `HOST,akmcdnoversea-tw.inter.ptqy.gitv.tv -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,gitv.tv -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,akmcdnoversea-tw.inter.ptqy.gitv.tv -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2573. semantic-overlap / host-inside-host-suffix
- left: `HOST,chuangcachecdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,chuangcachecdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2574. semantic-overlap / host-inside-host-suffix
- left: `HOST,chuangcachecdnoversea-tw.inter.ptqy.gitv.tv -> 国际媒体 (blackmatrix-global-media-asian)`
- right: `HOST-SUFFIX,gitv.tv -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST,chuangcachecdnoversea-tw.inter.ptqy.gitv.tv -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2575. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2576. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,intl-rcd.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,intl-rcd.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2577. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,intl-subscription.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,intl-subscription.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2578. semantic-overlap / nested-host-suffix
- left: `HOST-SUFFIX,intl.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `HOST-SUFFIX,iqiyi.com -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,intl.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2579. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,intl.iqiyi.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,intl.iqiyi.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2580. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,intl-rcd.iqiyi.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,intl-rcd.iqiyi.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2581. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,intl-subscription.iqiyi.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,intl-subscription.iqiyi.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2582. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,cache.video.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- decision: `ordered-overlap` -> `HOST,cache.video.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2583. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST-SUFFIX,inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2584. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST-SUFFIX,intl-rcd.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,intl-rcd.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2585. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST-SUFFIX,intl-subscription.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,intl-subscription.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2586. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST-SUFFIX,intl.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,intl.iqiyi.com -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2587. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,akmcdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `ordered-overlap` -> `HOST,akmcdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2588. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,qiyi -> direct (blackmatrix-china-streaming-iqiyi)`
- right: `HOST,chuangcachecdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)`
- decision: `ordered-overlap` -> `HOST,chuangcachecdnoversea-tw.inter.iqiyi.com -> 国际媒体 (blackmatrix-global-media-asian)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2589. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,118.26.32.178/32 -> 国际媒体 (rulego-global-media)`
- right: `IP-CIDR,118.26.32.0/23 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,118.26.32.178/32 -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2590. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,118.26.32.162/32 -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `IP-CIDR,118.26.32.0/23 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,118.26.32.162/32 -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2591. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,23.211.15.0/24 -> 国际媒体 (blackmatrix-global-media-iqiyi-intl)`
- right: `IP-CIDR,23.211.15.99/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,23.211.15.99/32 -> direct (blackmatrix-china-streaming-iqiyi)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2592. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,203.74.95.128/28 -> 国际媒体 (restore-published-global-media)`
- right: `IP-CIDR,203.74.95.131/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,203.74.95.131/32 -> direct (blackmatrix-china-streaming-iqiyi)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2593. semantic-overlap / ip-cidr-overlap
- left: `IP-CIDR,203.74.95.128/28 -> 国际媒体 (restore-published-global-media)`
- right: `IP-CIDR,203.74.95.139/32 -> direct (blackmatrix-china-streaming-iqiyi)`
- decision: `ordered-overlap` -> `IP-CIDR,203.74.95.139/32 -> direct (blackmatrix-china-streaming-iqiyi)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## global-media ↔ china-direct

### 2594. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,trip.com -> direct (blackmatrix-direct)`
- right: `HOST-SUFFIX,disneychannelroadtrip.com -> 国际媒体 (blackmatrix-global-media-disney)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,disneychannelroadtrip.com -> 国际媒体 (blackmatrix-global-media-disney)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## global-media ↔ proxy

### 2595. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,abc.com -> 国际媒体 (blackmatrix-global-media-disney)`
- right: `HOST-SUFFIX,abc.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,abc.com -> 国际媒体 (blackmatrix-global-media-disney)` (The configured business-category priority applies to this exact conflict.)

### 2596. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,naver.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,naver.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,naver.com -> 国际媒体 (rulego-global-media)` (An explicit value-category override applies to this exact conflict.)

### 2597. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,now.com -> 国际媒体 (blackmatrix-global-media-hbo)`
- right: `HOST-SUFFIX,now.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST-SUFFIX,now.com -> 国际媒体 (blackmatrix-global-media-hbo)` (The configured business-category priority applies to this exact conflict.)

### 2598. semantic-overlap / host-inside-host-suffix
- left: `HOST,api.viu.now.com -> 国际媒体 (rulego-global-media)`
- right: `HOST-SUFFIX,now.com -> 全球加速 (rulego-proxy)`
- decision: `ordered-overlap` -> `HOST,api.viu.now.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2599. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,googlevideo.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST-SUFFIX,googlevideo.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2600. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)`
- decision: `ordered-overlap` -> `HOST,youtubei.googleapis.com -> 国际媒体 (rulego-global-media)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## game-store ↔ china-direct

### 2601. semantic-overlap / host-inside-host-suffix
- left: `HOST,account-public-service-prod03.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,account-public-service-prod03.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2602. semantic-overlap / host-inside-host-suffix
- left: `HOST,launcher-public-service-prod06.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,launcher-public-service-prod06.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2603. semantic-overlap / host-inside-host-suffix
- left: `HOST,entitlement-public-service-prod08.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,entitlement-public-service-prod08.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2604. semantic-overlap / host-inside-host-suffix
- left: `HOST,catalog-public-service-prod06.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,catalog-public-service-prod06.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2605. semantic-overlap / host-inside-host-suffix
- left: `HOST,orderprocessor-public-service-ecomprod01.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,orderprocessor-public-service-ecomprod01.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2606. semantic-overlap / host-inside-host-suffix
- left: `HOST,launcherwaitingroom-public-service-prod06.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,launcherwaitingroom-public-service-prod06.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2607. semantic-overlap / host-inside-host-suffix
- left: `HOST,launcher-website-prod07.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,launcher-website-prod07.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2608. semantic-overlap / host-inside-host-suffix
- left: `HOST,accounts.launcher-website-prod07.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,accounts.launcher-website-prod07.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2609. semantic-overlap / host-inside-host-suffix
- left: `HOST,accountportal-website-prod07.ol.epicgames.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,ol.epicgames.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,accountportal-website-prod07.ol.epicgames.com -> 游戏商店 (custom-game-store)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## game-store ↔ proxy

### 2610. exact-policy / same-rule-different-policy
- left: `HOST-SUFFIX,steamcommunity.com -> 游戏商店 (custom-game-store)`
- right: `HOST-SUFFIX,steamcommunity.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-value-category` -> `HOST-SUFFIX,steamcommunity.com -> 游戏商店 (custom-game-store)` (An explicit value-category override applies to this exact conflict.)

## china-services ↔ proxy

### 2611. semantic-overlap / host-inside-host-suffix
- left: `HOST,login.alibaba.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,alibaba.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,login.alibaba.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2612. semantic-overlap / host-inside-host-suffix
- left: `HOST,merchant-rating.alibaba.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,alibaba.com -> direct (blackmatrix-china-services-alibaba)`
- decision: `ordered-overlap` -> `HOST,merchant-rating.alibaba.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2613. semantic-overlap / host-inside-host-suffix
- left: `HOST,c.mi.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,mi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,c.mi.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2614. semantic-overlap / host-inside-host-suffix
- left: `HOST,new.c.mi.com -> 全球加速 (rulego-proxy)`
- right: `HOST-SUFFIX,mi.com -> direct (blackmatrix-china-services-xiaomi)`
- decision: `ordered-overlap` -> `HOST,new.c.mi.com -> 全球加速 (rulego-proxy)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## china-direct ↔ proxy

### 2615. exact-policy / same-rule-different-policy
- left: `HOST,itunes.apple.com -> direct (blackmatrix-direct)`
- right: `HOST,itunes.apple.com -> 全球加速 (rulego-proxy)`
- decision: `prefer-category` -> `HOST,itunes.apple.com -> direct (blackmatrix-direct)` (The configured business-category priority applies to this exact conflict.)

### 2616. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,mtalk.google.com -> direct (blackmatrix-google)`
- decision: `ordered-overlap` -> `HOST,mtalk.google.com -> direct (blackmatrix-google)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2617. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt1-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt1-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2618. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt2-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt2-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2619. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt3-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt3-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2620. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt4-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt4-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2621. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt5-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt5-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2622. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt6-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt6-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2623. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt7-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt7-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

### 2624. semantic-overlap / host-keyword-overlap
- left: `HOST-KEYWORD,google -> 全球加速 (rulego-proxy)`
- right: `HOST,alt8-mtalk.google.com -> direct (blackmatrix-direct)`
- decision: `ordered-overlap` -> `HOST,alt8-mtalk.google.com -> direct (blackmatrix-direct)` (Both rules are retained. A more specific rule must be evaluated before its broader overlap.)

## Shared infrastructure audit

| Category | Rule | Risk | Reason | Source |
| --- | --- | --- | --- | --- |
| `ai` | `HOST-SUFFIX,algolia.net` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,auth0.com` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,identrust.com` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,intercom.io` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,intercomcdn.com` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,launchdarkly.com` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,segment.io` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,sentry.io` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `ai` | `HOST-SUFFIX,stripe.com` | `high` | `shared-infrastructure-root` | `blackmatrix-openai` |
| `netflix` | `HOST-SUFFIX,cookielaw.org` | `high` | `shared-infrastructure-root` | `blackmatrix-netflix` |
| `netflix` | `HOST-SUFFIX,onetrust.com` | `high` | `shared-infrastructure-root` | `blackmatrix-netflix` |
| `netflix` | `HOST-SUFFIX,us-west-2.amazonaws.com` | `high` | `shared-infrastructure-root` | `blackmatrix-netflix` |
| `apple` | `HOST-SUFFIX,digicert.com` | `high` | `shared-infrastructure-root` | `blackmatrix-apple` |
| `microsoft` | `HOST-SUFFIX,azure.com` | `medium` | `shared-infrastructure-root` | `blackmatrix-microsoft` |
| `microsoft` | `HOST-SUFFIX,azureedge.net` | `medium` | `shared-infrastructure-root` | `blackmatrix-microsoft` |
| `microsoft` | `HOST-SUFFIX,azurefd.net` | `medium` | `shared-infrastructure-root` | `blackmatrix-microsoft` |
| `microsoft` | `HOST-SUFFIX,edgesuite.net` | `medium` | `shared-infrastructure-root` | `blackmatrix-microsoft` |
