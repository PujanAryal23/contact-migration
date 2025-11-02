import requests
from config import KLAVIYO_API_KEY

def map_to_klaviyo_format(omnisend_contact):
    """Map Omnisend contact JSON to Klaviyo bulk import format."""
    properties = {}

    # Basic info
    if omnisend_contact.get("firstName"):
        properties["first_name"] = omnisend_contact["firstName"]
    if omnisend_contact.get("lastName"):
        properties["last_name"] = omnisend_contact["lastName"]
    if omnisend_contact.get("phone") and omnisend_contact["phone"].get("phoneNumber"):
        properties["phone_number"] = omnisend_contact["phone"]["phoneNumber"]
    if omnisend_contact.get("tags"):
        properties["tags"] = omnisend_contact["tags"]
    if omnisend_contact.get("customProperties"):
        properties.update(omnisend_contact["customProperties"])

    # Map channels
    channels = omnisend_contact.get("channels", [])
    for ch in channels:
        if ch["name"] == "email":
            properties["email_status"] = ch.get("status")
            properties["email_last_opt_in"] = ch.get("lastOptInDate")
        elif ch["name"] == "sms":
            properties["sms_status"] = ch.get("status")
            properties["sms_last_opt_in"] = ch.get("lastOptInDate")

    return {
        "type": "profile",
        "attributes": {
            "email": omnisend_contact.get("email"),
            "properties": properties
        }
    }

def build_klaviyo_payload(contacts):
    """Build payload for Klaviyo Bulk Profile Import API."""
    payload = {
        "data": {
            "type": "profile-bulk-import-job",
            "attributes": {
                "profiles": {
                    "data": contacts
                }
            }
        }
    }
    return payload

def import_to_klaviyo(contacts):
    """Send contacts to Klaviyo Bulk Profile Import API."""
    url = "https://a.klaviyo.com/api/profile-bulk-import-jobs"
    headers = {
        "accept": "application/vnd.api+json",
        "revision": "2025-10-15",
        "content-type": "application/vnd.api+json",
        "Authorization": f"Klaviyo-API-Key {KLAVIYO_API_KEY}"
    }

    payload = build_klaviyo_payload(contacts)
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 202:
        print(f"Successfully imported {len(contacts)} contacts to Klaviyo")
    else:
        print(f"Failed to import contacts: {response.status_code} {response.text}")



