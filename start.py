from playwright.sync_api import sync_playwright
#open browser, go to klms and browser closes.
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://klms.kaist.ac.kr")

    print("login manually ")
    input("Press enter after logging in")
    
    context.storage_state(path="auth.json")
    print("session saved in auth.json")
