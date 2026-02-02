# Sentinel Journal

This journal documents CRITICAL security learnings, vulnerability patterns, and prevention strategies.

## 2026-02-02 - Secure Static HTML Pattern
**Vulnerability:** Static HTML files served without security headers are vulnerable to XSS and data leaks.
**Learning:** In the absence of server configuration access, meta tags can enforce Content-Security-Policy and Referrer-Policy.
**Prevention:** Use the standard secure boilerplate with `<meta http-equiv="Content-Security-Policy">` and `<meta name="referrer">` for all new HTML files.
