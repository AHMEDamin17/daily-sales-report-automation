import os
import mysql.connector
import pandas as pd
from datetime import date
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import base64

# ---------------- CONFIG ---------------- #
CREDENTIALS_FILE = your credentials name
TOKEN_FILE = "token.json"
SCOPES = ['https://www.googleapis.com/auth/gmail.send']

SENDER_EMAIL = sender mail
RECEIVER_EMAIL = receiver mail
REPORTS_DIR = "reports"

# ---------------- DATABASE ---------------- #
def fetch_sales_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",      
        password="",      
        database="python" 
    )
    query = "SELECT date, product, quantity, price FROM sales WHERE date = %s"
    df = pd.read_sql(query, conn, params=[date.today()])
    conn.close()
    return df

# ---------------- REPORT ---------------- #
def generate_report():
    df = fetch_sales_data()
    if df.empty:
        print("No sales data for today.")
        return None

    df["Total"] = df["quantity"] * df["price"]

    if not os.path.exists(REPORTS_DIR):
        os.makedirs(REPORTS_DIR)

    filename = os.path.join(REPORTS_DIR, f"daily_report_{date.today()}.xlsx")
    df.to_excel(filename, index=False)

    print(f" Report generated: {filename}")
    return {"report_file": filename}

# ---------------- GMAIL AUTH ---------------- #
def gmail_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)

# ---------------- EMAIL ---------------- #
def send_email(report):
    service = gmail_service()

    message = MIMEMultipart()
    message["to"] = RECEIVER_EMAIL
    message["from"] = SENDER_EMAIL
    message["subject"] = f"Daily Sales Report - {date.today()}"

    body = MIMEText("Hi,\n\nPlease find attached today's sales report.\n\nRegards,\nAutomation Bot")
    message.attach(body)

    # Attach file
    with open(report["report_file"], "rb") as f:
        mime = MIMEBase("application", "octet-stream")
        mime.set_payload(f.read())
        encoders.encode_base64(mime)
        mime.add_header("Content-Disposition", "attachment", filename=os.path.basename(report["report_file"]))
        message.attach(mime)

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    service.users().messages().send(userId="me", body={"raw": raw}).execute()

    print(f" Email sent to {RECEIVER_EMAIL} with report {report['report_file']}")

# ---------------- MAIN ---------------- #
def job():
    report = generate_report()
    if report:
        send_email(report)

if __name__ == "__main__":
    print(f"Current Working Directory: {os.getcwd()}")
    job()
