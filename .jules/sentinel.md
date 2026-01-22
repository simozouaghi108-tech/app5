# Sentinel Journal

## 2024-05-22 - Secure HTML Boilerplate
**Vulnerability:** Empty HTML file lacking security headers.
**Learning:** Security headers like CSP and Referrer-Policy can be set via meta tags, but others like `frame-ancestors` and `X-Content-Type-Options` are ignored in meta tags and must be set via HTTP headers.
**Prevention:** Use the standard secure HTML boilerplate for all new HTML files, but ensure server configuration handles the remaining headers.
