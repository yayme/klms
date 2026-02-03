from playwright.sync_api import sync_playwright
import os
import hashlib
import start
url="https://klms.kaist.ac.kr/local/lmsnotification/index.php"
file="last.html"
def hash_text(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()
for i in range(2):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")
        page = context.new_page()

        page.goto(url, wait_until="networkidle")
        page.wait_for_load_state("networkidle")
        current_url=page.url
        if "login" in current_url or "sso" in current_url:
            print("Session expired. Please login again.")
            browser.close()
            # Exit the context manager before calling start.main()
            break
        else:
            region=page.locator("#region-main")
            new_data=region.inner_text()
            break

# Check if we need to re-login
if "login" in current_url or "sso" in current_url:
    start.main()
    # After logging in, re-run the script
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")
        page = context.new_page()
        page.goto(url, wait_until="networkidle")
        page.wait_for_load_state("networkidle")
        region=page.locator("#region-main")
        new_data=region.inner_text()

if not os.path.exists(file):
    with open(file,"w",encoding="utf-8") as f:
        f.write(new_data)
    print("first run.baseline saved")
    exit()

with open(file,"r",encoding="utf-8") as f:
    old_data=f.read()

if  hash_text(old_data)!=hash_text(new_data):
    print("New notification!")
    with open(file,"w",encoding="utf-8") as f:
        f.write(new_data)
        print(new_data[:100])
else:
    print("no change")
    print(new_data[:100])
    