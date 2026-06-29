import requests
import smtplib

URL = "https://reservation.frontdesksuite.com/wuppertal/kfz/ReserveTime/TimeSelection?pageId=f009db06-d107-43f6-a68a-2dafead684e2&buttonId=fca8673f-d78b-4e3a-b6f2-9a36c607c254&culture=de"

EMAIL = "ibrahim.wanes@gmail.com"
APP_PASSWORD = "PUT_APP_PASSWORD_HERE"

def send_email():
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(EMAIL, APP_PASSWORD)

    msg = "Subject: 🚗 موعد متاح!\n\nفي موعد جديد! ادخل بسرعة: " + URL

    server.sendmail(EMAIL, EMAIL, msg)
    server.quit()

def check():
    r = requests.get(URL, timeout=10)
    text = r.text.lower()

    # إذا ما في "keine termine"
    if "keine termine" not in text:
        send_email()

check()
