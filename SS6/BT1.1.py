import smtplib
import json
import os
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from jinja2 import Template
load_dotenv()
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
SUBJECT = os.getenv("EMAIL_SUBJECT")
html_template = open("SS6/html_template/news.html",encoding="utf-8").read()
text_template = open("emails_template/plaintext/news.txt",encoding="utf-8").read()
html_tpl = Template(html_template)
text_tpl = Template(text_template)
with open("data.json", encoding="utf-8") as f:
    data = json.load(f)
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(SENDER_EMAIL, EMAIL_PASSWORD)
for item in data:
    receiver = item["email"]
    html_body = html_tpl.render(top_news=item["top_news"],news_list=item["news_list"])
    text_body = text_tpl.render(top_news=item["top_news"],news_list=item["news_list"])
    msg = MIMEMultipart("alternative")
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver
    msg["Subject"] = SUBJECT
    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))
    server.sendmail(SENDER_EMAIL, receiver, msg.as_string())
server.quit()
print("Gửi email thành công!")