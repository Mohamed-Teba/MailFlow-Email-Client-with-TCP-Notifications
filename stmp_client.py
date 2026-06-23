import smtplib
import imaplib
import email
from email.message import EmailMessage
import getpass
import ssl

            

def send_email():
    smtp_server = input("Enter SMTP Server Address: ").strip()
    smtp_port = int(input("Enter SMTP Server Port: ").strip())
    username = input("SMTP Username: ").strip()
    password = getpass.getpass('SMTP Password: ').strip()

    to_address = input("Email Address: ").strip()
    subject = input("Subject: ").strip()
    body = input("Body: ").strip()

    message = EmailMessage()
    message["From"] = username
    message["To"] = to_address
    message["Subject"] = subject
    message.set_content(body)

    try:
        if smtp_port == 465:
            with smtplib.SMTP_SSL(smtp_server, smtp_port, context=ssl.create_default_context()) as server:
                server.login(username, password)
                server.send_message(message)

        else:
            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls(context=ssl.create_default_context())
                server.login(username, password)
                server.send_message(message)
        print("Email Sent Successfully !")

    except Exception as error:
        print("Error Sending Email: ", error)



def read_latest_email():
    imap_server = input("Enter IMAP Server Address: ").strip()
    imap_port = int(input("Enter IMAP Server Port: ").strip())
    username = input("IMAP Username: ").strip()
    password = getpass.getpass('IMAP Password: ').strip()

    try:
        with imaplib.IMAP4(imap_server, imap_port) as imap:
            imap.login(username, password)
            imap.select("INBOX")

            type, data = imap.search(None, "ALL")
            if type != "OK" or not data or not data[0]:
                print("Inbox Empty Or Search Not Successful !")
                return

            latest_id = data[0].split()[-1]
            type, message_data = imap.fetch(latest_id, "(RFC822)")
            if type != "OK" or not message_data:
                return

            message = email.message_from_bytes(message_data[0][1])
            print(f"Subject: {message.get('Subject', '(no subject)')}")

            if message.is_multipart():
                for part in message.walk():
                    if part.get_content_type() == "text/plain" and "attachment" not in str(part.get("Content-Disposition")):
                        charset= part.get_content_charset() or "utf-8"
                        print("Body:\n", part.get_payload(decode=True).decode(charset, errors="replace"))
    except Exception as error:
         print("Error Reading Email: ", error)



def main():
    while True:
        print("Simple Email Client")
        print("1. Send Email (SMTP)")
        print("2. Read Last Email (IMAP)")
        print("3. Exit")

        choice = input("Enter Your Choice: ").strip()

        match choice:
            case "1":
                send_email()
            case "2":
                read_latest_email()
            case "3":
                print("Exiting !")
                break
            case _:
                print("Invalid Choice !")



if __name__ == "__main__":
    main()