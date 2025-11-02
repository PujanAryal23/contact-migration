from dotenv import load_dotenv
import os

load_dotenv()

# Omnisend
OMNISEND_CONTACTS_URL = os.getenv("OMNISEND_CONTACTS_URL")
BROWSER_PERSISTENT_PATH = os.getenv("BROWSER_PERSISTENT_PATH", "./browser_profile")

# Klaviyo
KLAVIYO_API_KEY = os.getenv("KLAVIYO_API_KEY")
KLAVIYO_LIST_ID = os.getenv("KLAVIYO_LIST_ID")