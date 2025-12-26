import requests
from bs4 import BeautifulSoup
import json, os
import smtplib
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
load_dotenv()

sender_email=os.environ.get("SENDER_EMAIL")
email_pass=os.environ.get("EMAIL_APP_PASS")
recivers_email=os.environ.get("RECIVERS_EMAIL")
FILE_PATH="C:/Users/ranab/OneDrive/Desktop/Legal Document Monitor/latest_news.json"
sebi_url=os.environ.get("SEBI_WEBSITE")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# Load History
old_data = []
if os.path.exists(FILE_PATH):
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as filp:
            old_data = json.load(filp)
    except json.JSONDecodeError:
        print("File was empty or corrupted. Starting fresh.")
else:
    print("No history found. This appears to be the first run.")

# Connect
try:
    response = requests.get(url=sebi_url, headers=headers)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"CRITICAL: Could not connect to SEBI. {e}")
    exit() 


# Scrape
soup=BeautifulSoup(response.text,"html.parser")
rows=soup.select(selector="tbody tr")

new_data=[]
for row in rows:
    cols=row.find_all(name="td")

    if len(cols)>0:
        date=cols[0].getText().strip().replace(",","")
        prnumber=cols[1].getText().strip()
        links=cols[2].find(name="a").get("href")
        title=cols[2].select_one(selector="a").getText()
        
        obj={
            "Date":date,
            "PR no.":prnumber,
            "Title":title,
            "Link":links
        }
        new_data.append(obj)

# See changes
has_changed=False
if not new_data:
    print("Warning: No data found on the website. Layout might have changed.")

elif not old_data:
    print("First run: Saving data...")
    has_changed = True

elif new_data[0] != old_data[0]:
    print(f"ALERT: NEW UPDATE DETECTED!")
    print(f"New: {new_data[0]['Title']}")
    item=new_data[0]
    has_changed = True
    # Send email
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recivers_email
        msg['Subject'] = f"Legal Alert: {item['Title'][:30]}..."

        body = f"New Document Released:\n\nTitle: {item['Title']}\nDate: {item['Date']}\nLink: {item['Link']}"
        msg.attach(MIMEText(body, 'plain', 'utf-8'))

        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=sender_email, password=email_pass)
            connection.send_message(msg) 
        print("Email Sent Successfully")
    except Exception as e:
        print(f"Email Failed. Error details: {e}")

else:
    print("No new updates found.")
    has_changed = False

# Update
if has_changed:
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(new_data, f, indent=4, ensure_ascii=False)
    print("Database updated.")
