# Sentinel Journal 🛡️

## 2026-02-05 - [Initial Security Baseline]
**Vulnerability:** Default HTML templates lack Content Security Policy and Referrer Policy, leaving new pages vulnerable to XSS and data leakage.
**Learning:** Establishing strict security defaults (CSP: `default-src 'self'`) at project inception prevents insecure dependencies and patterns from taking root.
**Prevention:** All HTML files must include strict `Content-Security-Policy` and `Referrer-Policy` meta tags.
