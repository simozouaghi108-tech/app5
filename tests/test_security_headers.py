from playwright.sync_api import sync_playwright
import sys

def verify_security_headers():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            page.goto("http://localhost:8000")
        except Exception as e:
            print(f"❌ Failed to load page: {e}")
            sys.exit(1)

        # Check for Content-Security-Policy
        csp_meta = page.locator('meta[http-equiv="Content-Security-Policy"]')
        if csp_meta.count() == 0:
            print("❌ CSP meta tag not found")
            sys.exit(1)

        csp_content = csp_meta.get_attribute("content")
        print(f"✅ CSP found: {csp_content}")

        # Check for Referrer-Policy
        referrer_meta = page.locator('meta[name="referrer"]')
        if referrer_meta.count() == 0:
            print("❌ Referrer-Policy meta tag not found")
            sys.exit(1)

        referrer_content = referrer_meta.get_attribute("content")
        print(f"✅ Referrer-Policy found: {referrer_content}")

        browser.close()

if __name__ == "__main__":
    verify_security_headers()
