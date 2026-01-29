from playwright.sync_api import sync_playwright
import os
import hashlib
url="https://klms.kaist.ac.kr/local/lmsnotification/index.php"
file="last.html"
def hash_text(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(storage_state="auth.json")
    page = context.new_page()

    page.goto(url, wait_until="networkidle")
    region=page.locator("#region-main")


    new_data=region.inner_text()
    
    browser.close()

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
else:
    print("no change")
    print(new_data[:100])
    