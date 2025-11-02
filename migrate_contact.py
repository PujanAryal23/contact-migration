from omnisend_interceptor import fetch_omnisend_contacts
from klaviyo_importer import map_to_klaviyo_format, import_to_klaviyo

def main():
    print("Fetching contacts from Omnisend...")
    omnisend_contacts = fetch_omnisend_contacts()
    
    if not omnisend_contacts:
        print("No contacts fetched. Exiting...")
        return

    print(f"Fetched {len(omnisend_contacts)} contacts")
    klaviyo_contacts = [map_to_klaviyo_format(c) for c in omnisend_contacts]

    print("Importing contacts to Klaviyo...")
    import_to_klaviyo(klaviyo_contacts)

if __name__ == "__main__":
    main()
