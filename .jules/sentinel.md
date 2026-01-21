## 2025-01-21 - [Secure HTML Foundation]
**Vulnerability:** Missing security headers (CSP, Referrer-Policy, X-Content-Type-Options) in static HTML entry point.
**Learning:** Static sites hosted without backend logic (implied by just index.html) rely heavily on meta tags for client-side security headers.
**Prevention:** Established a secure HTML5 boilerplate with strict CSP (`default-src 'self'`) as the standard for new HTML files in this project.
