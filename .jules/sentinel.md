## 2024-10-27 - Secure Static Site Pattern
**Vulnerability:** Empty or unconfigured HTML entry points lack default security controls, leaving them vulnerable to XSS and data leakage if content is added later without consideration.
**Learning:** Security should be built-in from the start (Secure by Default). Adding CSP and Referrer policies to the initial boilerplate prevents future vulnerabilities.
**Prevention:** Use a standard secure HTML boilerplate that includes strict Content-Security-Policy and Referrer-Policy meta tags for all new static sites.
