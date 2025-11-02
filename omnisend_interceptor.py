from playwright.sync_api import sync_playwright
from config import OMNISEND_CONTACTS_URL, BROWSER_PERSISTENT_PATH

def fetch_omnisend_contacts():
    """
    Login to Omnisend automatically if needed, navigate to contacts, 
    and capture network requests containing contact data.
    """
    contacts_data = []

    def capture_response(response):
            if "v2/contacts" in response.url and response.status == 200:
                try:
                    data = response.json()
                    contacts_data.extend(data.get("data", {}).get("contacts", []))
                except Exception as e:
                    print(f"Error parsing response: {e}")
                    
    with sync_playwright() as p:
        # Use Persistent Context To Avoid Email Verification On Every Login
        browser = p.chromium.launch_persistent_context(
            user_data_dir=BROWSER_PERSISTENT_PATH,
            headless=False,
            channel="chromium"
        )
        page = browser.new_page()
        page.on("response", capture_response)
        page.goto(OMNISEND_CONTACTS_URL, wait_until="domcontentloaded", timeout=100000)
        page.wait_for_timeout(20000)            
        browser.close()
        return contacts_data
