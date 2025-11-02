# Contact Migration Tool

A Python tool to migrate contacts from Omnisend to Klaviyo using browser automation and API integration.

## Overview

This project automates the process of extracting contact data from Omnisend and importing it into Klaviyo. It uses Playwright to intercept network requests from the Omnisend dashboard and then maps the contact data to Klaviyo's bulk import format.

## Features

- **Automated Contact Extraction**: Uses Playwright to intercept Omnisend API responses containing contact data
- **Persistent Browser Context**: Uses browser persistent context to avoid email verification on every login
- **Data Mapping**: Converts Omnisend contact format to Klaviyo's profile format
- **Bulk Import**: Uses Klaviyo's Bulk Profile Import API to efficiently import contacts
- **Contact Field Mapping**: Maps first name, last name, phone, email, tags, custom properties, and channel preferences

## Prerequisites

- Python 3.12 or higher
- Chrome/Chromium browser installed
- Omnisend account with login credentials
- Klaviyo API key

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd contact-migration
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Playwright browsers:
```bash
playwright install chromium
```

## Configuration

Create a `.env` file in the project root with the following variables:

```env
# Omnisend Configuration
OMNISEND_CONTACTS_URL=https://app.omnisend.com/contacts

# Klaviyo Configuration
KLAVIYO_API_KEY=your-klaviyo-api-key

# Optional: Browser Configuration
# BROWSER_PERSISTENT_PATH=./browser_profile
```

**Note**: The tool uses a persistent browser context, which means you'll need to log in to Omnisend manually the first time. After that, the browser session will be saved, and you won't need to enter credentials again (or deal with email verification).

### Getting Your Klaviyo API Key

1. Log in to your Klaviyo account
2. Navigate to Account > Settings > API Keys
3. Create a new API key or use an existing one
4. Copy the API key to your `.env` file

## Usage

Run the migration script:

```bash
python migrate_contact.py
```

The script will:
1. Launch a browser with persistent context (headless mode is disabled by default for visibility)
2. Navigate to your Omnisend contacts page
3. Use your existing logged-in session (from persistent context) - no credentials needed in `.env`
4. Intercept contact data from network requests
5. Map contacts to Klaviyo format
6. Import contacts to Klaviyo via their Bulk Profile Import API

**First-time setup**: When you run the script for the first time, you'll need to manually log in to Omnisend in the browser window that opens. This session will be saved and reused for subsequent runs, avoiding the need for email verification.

## Project Structure

```
contact-migration/
├── config.py                  # Configuration loader from environment variables
├── omnisend_interceptor.py    # Browser automation and contact extraction
├── klaviyo_importer.py        # Contact mapping and Klaviyo API integration
├── migrate_contact.py          # Main entry point
├── requirements.txt            # Python dependencies
├── .env                       # Environment variables (create this)
└── README.md                  # This file
```

## How It Works

### 1. Contact Extraction (`omnisend_interceptor.py`)
- Uses Playwright to launch a browser with persistent context to avoid email verification on every login
- Navigates to the Omnisend contacts page
- Uses existing browser session (from persistent context) - no automatic login required
- Intercepts network responses containing contact data (`v2/contacts` endpoint)
- Collects all contact information from the responses

### 2. Data Mapping (`klaviyo_importer.py`)
- Maps Omnisend contact structure to Klaviyo profile format
- Preserves contact information:
  - First name, last name
  - Email address
  - Phone number
  - Tags
  - Custom properties
  - Email and SMS channel preferences

### 3. Import (`klaviyo_importer.py`)
- Builds payload in Klaviyo's Bulk Profile Import format
- Sends contacts to Klaviyo's API endpoint
- Handles responses and reports success/failure

## Contact Field Mapping

| Omnisend Field | Klaviyo Field |
|----------------|---------------|
| `firstName` | `first_name` |
| `lastName` | `last_name` |
| `email` | `email` |
| `phone.phoneNumber` | `phone_number` |
| `tags` | `tags` |
| `customProperties.*` | `properties.*` |
| `channels[email].status` | `email_status` |
| `channels[email].lastOptInDate` | `email_last_opt_in` |
| `channels[sms].status` | `sms_status` |
| `channels[sms].lastOptInDate` | `sms_last_opt_in` |

## Troubleshooting

### Browser not launching
- Ensure Chromium is installed: `playwright install chromium`
- Check that `BROWSER_PERSISTENT_PATH` in `.env` points to a valid directory (defaults to `./browser_profile`)

### Login issues
- On first run, manually log in to Omnisend when the browser window opens
- The persistent context will save your session for future runs
- If you're seeing login prompts on every run, check that the `BROWSER_PERSISTENT_PATH` directory is writable and persists between runs
- Clear the browser profile directory and log in again if session gets corrupted

### API import failures
- Verify your Klaviyo API key is correct and has the necessary permissions
- Check Klaviyo API response messages for specific error details

### No contacts fetched
- Ensure you're navigating to the correct Omnisend contacts page
- Wait time may need adjustment if contacts load slowly (currently set to 20 seconds)

## Security Notes

- **Never commit your `.env` file** - it contains sensitive credentials
- Keep your API keys secure and rotate them regularly
- The `.env` file is included in `.gitignore` by default

## Dependencies

- `playwright==1.40.0` - Browser automation
- `requests==2.31.0` - HTTP requests to Klaviyo API
- `python-dotenv==1.0.0` - Environment variable management


