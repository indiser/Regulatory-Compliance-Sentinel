# ⚖️ Legal Document Monitor

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Legal Document Monitor** is a robust Python automation tool designed to track the Securities and Exchange Board of India (SEBI) website for the latest press releases. It ensures you never miss critical regulatory updates by sending real-time email notifications whenever new documents are published.

---

## 📋 Table of Contents

- Features
- How it Works
- Project Structure
- Installation
- Configuration
- Usage
- Automation
- Disclaimer

---

## ✨ Features

- **Automated Scraping**: Periodically checks the SEBI press releases page for new content.
- **Change Detection**: Intelligently compares the latest data against a local history (`latest_news.json`) to identify new entries.
- **Email Alerts**: Sends instant notifications to configured recipients with details of the new press release.
- **Data Persistence**: Maintains a historical record of scraped data in JSON format.
- **Error Resilience**: Includes robust handling for network timeouts and parsing errors.

## ⚙️ How it Works

The script performs the following operations:
1.  **Fetch**: Connects to the SEBI website URL.
2.  **Parse**: Extracts press release details (Date, PR No, Title, Link) using `BeautifulSoup`.
3.  **Compare**: Checks the latest entry against the stored `latest_news.json` file.
4.  **Notify**: If a discrepancy (new item) is found, it triggers an email via SMTP.
5.  **Update**: Saves the new list to the JSON file for future comparisons.

## 📂 Project Structure

```text
legal-document-monitor/
├── main.py              # Entry point of the application
├── latest_news.json     # Database of scraped press releases
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (Secrets)
└── README.md            # Project documentation
```

## 🚀 Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd legal-document-monitor
    ```

2.  **Install dependencies:**
    Ensure you have a `requirements.txt` containing `requests`, `beautifulsoup4`, and `python-dotenv`.
    ```bash
    pip install -r requirements.txt
    ```

## 🔧 Configuration

Security is paramount. We use environment variables to manage credentials.

1.  Create a `.env` file in the root directory.
2.  Add the following configuration keys:

    ```ini
    # Email Configuration
    SENDER_EMAIL="your_sender_email@gmail.com"
    EMAIL_APP_PASS="your_gmail_app_password"  # Use an App Password, not your login password
    RECIVERS_EMAIL="recipient_email@example.com"

    # Target Configuration
    SEBI_WEBSITE="https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=6&ssid=23&smid=0"
    ```

    > **Note**: For Gmail, you must enable 2-Step Verification and generate an App Password.

## 🏃 Usage

To execute the monitor manually:

```bash
python main.py
```

The script will run once, check for updates, and exit.

### Scheduling

To run the script periodically, you can set up a cron job (on Linux/macOS) or a task in the Task Scheduler (on Windows).

For example, to run the script every hour, you can add the following to your crontab:

```
0 * * * * /usr/bin/python /path/to/your/project/main.py
```

## Disclaimer

This script is for informational purposes only. The accuracy and availability of the data depend on the SEBI website. The author is not responsible for any issues arising from the use of this script.
