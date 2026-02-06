## 2026-02-06 - Establishing Content Security Policy Baseline
**Vulnerability:** Absence of Content Security Policy (CSP) in static HTML files leaves the application vulnerable to Cross-Site Scripting (XSS) and data injection attacks.
**Learning:** In static hosting environments where HTTP headers cannot be easily configured, security policies must be enforced via HTML meta tags.
**Prevention:** Always include `<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self';">` in the document head to strictly limit resource loading to the same origin.
