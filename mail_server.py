import smtplib
import imaplib
import email
import socket
from email.message import EmailMessage
from plyer import notification
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

# ---------------- Notifications ----------------
def send_notification(message):
    notification.notify(
        title="Simple Email Client",
        message=message,
        timeout=5
    )
    print(f"[Notification] {message}")

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(("127.0.0.1", 9999))
            s.sendall(message.encode("utf-8"))
            print("[TCP] Sent to notification server")
    except Exception as e:
        print(f"[TCP Notification Error] {e}")

# ---------------- Send Email ----------------
# ---------------- Send Email with STARTTLS ----------------
def send_email(smtp_server, smtp_port, username, password, to_address, subject, body):
    message = EmailMessage()
    message["From"] = username or "test@local"
    message["To"] = to_address
    message["Subject"] = subject
    message.set_content(body)

    try:
        print(f"[SMTP] Connecting to {smtp_server}:{smtp_port} with STARTTLS...")
        with smtplib.SMTP(smtp_server, smtp_port, timeout=10) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            if username and password:
                server.login(username, password)
            server.send_message(message)

        print(f"[SMTP] Email sent to {to_address} with subject: {subject}")
        send_notification("Email Sent Successfully")
        messagebox.showinfo("Success", "Email sent successfully!")

    except Exception as error:
        print(f"[SMTP Error] {error}")
        send_notification("Email Sending Failed")
        messagebox.showerror("Error", f"Error sending email:\n{error}")

# ---------------- Read Last Email ----------------
def read_latest_email(imap_server, imap_port, username, password, target_email, output_text):
    try:
        print(f"[IMAP] Connecting to {imap_server}:{imap_port}...")
        with imaplib.IMAP4(imap_server, imap_port) as imap:
            imap.login(username, password)
            imap.select("INBOX")
            typ, data = imap.search(None, f'(TO "{target_email}")')

            if typ != "OK" or not data or not data[0]:
                print(f"[IMAP] No emails found for {target_email}")
                messagebox.showinfo("Info", f"No emails found for {target_email}.")
                return

            latest_id = data[0].split()[-1]
            typ, message_data = imap.fetch(latest_id, "(RFC822)")

            if typ != "OK" or not message_data:
                print("[IMAP] Failed to fetch the latest email.")
                return

            message = email.message_from_bytes(message_data[0][1])
            subject = message.get("Subject", "(no subject)")
            from_addr = message.get("From", "")
            print(f"[IMAP] Latest email from: {from_addr}, Subject: {subject}")
            send_notification("Email Received Successfully")

            body = ""
            if message.is_multipart():
                for part in message.walk():
                    if part.get_content_type() == "text/plain" and "attachment" not in str(part.get("Content-Disposition")):
                        body = part.get_payload(decode=True).decode(part.get_content_charset() or "utf-8", errors="replace")
                        break
            else:
                body = message.get_payload(decode=True).decode(message.get_content_charset() or "utf-8", errors="replace")

            output_text.config(state='normal')
            output_text.delete(1.0, tk.END)
            output_text.insert(tk.END, f"From: {from_addr}\nTo: {target_email}\nSubject: {subject}\n\n{body}")
            output_text.config(state='disabled')

    except Exception as error:
        print(f"[IMAP Error] {error}")
        messagebox.showerror("Error", f"Error reading email:\n{error}")

root = tk.Tk()
root.title("Simple Email Client")
root.geometry("700x550")
root.configure(bg="#F7F7F7")
root.resizable(False, False)

style = ttk.Style(root)
style.theme_use("clam")
style.configure("TNotebook.Tab", font=("Helvetica", 12), padding=[10,5])
style.configure("TLabel", font=("Helvetica", 11), background="#F7F7F7")
style.configure("TButton", font=("Helvetica", 11), padding=5)

tab_control = ttk.Notebook(root)

def create_labeled_entry(parent, label, row, show=None):
    ttk.Label(parent, text=label).grid(row=row, column=0, sticky="e", padx=10, pady=6)
    entry = ttk.Entry(parent, width=35, show=show)
    entry.grid(row=row, column=1, padx=10, pady=6)
    return entry

send_tab = ttk.Frame(tab_control)
tab_control.add(send_tab, text='Send Email')

smtp_entry = create_labeled_entry(send_tab, "SMTP Server", 0)
port_entry = create_labeled_entry(send_tab, "SMTP Port", 1)
user_entry = create_labeled_entry(send_tab, "Username", 2)
pass_entry = create_labeled_entry(send_tab, "Password", 3, show="*")
to_entry = create_labeled_entry(send_tab, "To", 4)
subject_entry = create_labeled_entry(send_tab, "Subject", 5)

ttk.Label(send_tab, text="Body").grid(row=6, column=0, sticky="ne", padx=10, pady=6)
body_text = scrolledtext.ScrolledText(send_tab, width=50, height=10, wrap=tk.WORD)
body_text.grid(row=6, column=1, padx=10, pady=6)

send_button = ttk.Button(send_tab, text="Send Email",
    command=lambda: send_email(
        smtp_entry.get(),
        int(port_entry.get()),
        user_entry.get(),
        pass_entry.get(),
        to_entry.get(),
        subject_entry.get(),
        body_text.get(1.0, tk.END)
    ))
send_button.grid(row=7, column=1, pady=10, sticky="e")

read_tab = ttk.Frame(tab_control)
tab_control.add(read_tab, text='Read Last Email')

imap_entry = create_labeled_entry(read_tab, "IMAP Server", 0)
imap_port_entry = create_labeled_entry(read_tab, "IMAP Port", 1)
imap_user_entry = create_labeled_entry(read_tab, "Username", 2)
imap_pass_entry = create_labeled_entry(read_tab, "Password", 3, show="*")
target_email_entry = create_labeled_entry(read_tab, "Recipient Email", 4)

output_text = scrolledtext.ScrolledText(read_tab, width=65, height=15, state='disabled', wrap=tk.WORD)
output_text.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

read_button = ttk.Button(read_tab, text="Read Last Email",
    command=lambda: read_latest_email(
        imap_entry.get(),
        int(imap_port_entry.get()),
        imap_user_entry.get(),
        imap_pass_entry.get(),
        target_email_entry.get(),
        output_text
    ))
read_button.grid(row=6, column=1, pady=10, sticky="e")

tab_control.pack(expand=1, fill="both", padx=10, pady=10)

root.mainloop()
