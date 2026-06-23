# 📧 **MailFlow — Python Email Client with TCP Notifications**

**A Complete Email Client Application with SMTP/IMAP Protocols, GUI Interface & Real-Time TCP Notifications**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SMTP](https://img.shields.io/badge/SMTP-Protocol-FF6B6B?style=for-the-badge)
![IMAP](https://img.shields.io/badge/IMAP-Protocol-4ECDC4?style=for-the-badge)
![TCP](https://img.shields.io/badge/TCP-Notification_Server-45B7D1?style=for-the-badge)
![SSL](https://img.shields.io/badge/SSL/TLS-Encrypted-2ECC71?style=for-the-badge)
![GUI](https://img.shields.io/badge/GUI-tkinter-FF9F43?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

### ✉️ **Send** • **Receive** • **Notify** • **Analyze**

**Connect, Send, and Receive** emails securely using SMTP and IMAP protocols with a clean graphical interface, real-time push notifications, and full Wireshark packet analysis support.

## 📋 **Project Overview**

This project is a **complete email client application** developed as part of the Computer Networks course at Alexandria National University. It demonstrates practical implementation of core networking protocols and concepts:

- **SMTP (Port 465/587)** — Send emails with TLS/SSL encryption
- **IMAP (Port 993)** — Fetch and read emails securely
- **TCP Notification Server (Port 9999)** — Local real-time status notifications
- **GUI Interface** — User-friendly tkinter-based interface
- **Wireshark Analysis** — Full packet capture and performance measurement

**Perfect for learning email protocols, socket programming, network security, and performance analysis.**

## 🚀 **Key Features**

| Feature | Description | Icon |
|---------|-------------|------|
| **📤 SMTP Email Sending** | Send emails via SMTP with STARTTLS/SSL | 📤 |
| **📥 IMAP Email Receiving** | Fetch latest email with subject & body | 📥 |
| **🔒 SSL/TLS Encryption** | Secure connections on ports 465, 587, 993 | 🔒 |
| **🔔 Push Notifications** | Desktop alerts via Plyer for all actions | 🔔 |
| **🖥️ tkinter GUI** | Clean dual-tab interface (Send/Read) | 🖥️ |
| **📡 TCP Notification Server** | Local server for status messages | 📡 |
| **📊 Wireshark Analysis** | Complete packet capture & analysis | 📊 |
| **⚡ Performance Metrics** | Latency, throughput & packet counting | ⚡ |
| **🛡️ Error Handling** | Graceful exception handling throughout | 🛡️ |
| **🧪 Local Testing** | smtp4dev integration for safe testing | 🧪 |

## 🛠️ **Tech Stack**

- **Core**: Python 3.x
- **Email Protocols**: `smtplib`, `imaplib`, `email`
- **GUI**: `tkinter` (standard library)
- **Notifications**: `plyer` (cross-platform desktop notifications)
- **Security**: `ssl` (TLS/SSL encryption)
- **Network Analysis**: Wireshark
- **Testing**: smtp4dev (local SMTP/IMAP server)

## 📁 **Project Structure**

```bash
mailflow-email-client/
├── mail_client.py          # Main email client with GUI (SMTP + IMAP)
├── server.py               # TCP Notification Server (port 9999)
├── smtp_client.py          # CLI version of email client
├── ComputerNetworks_Project.pdf    # Project assignment document
├── Computer_Networks_Report.Pdf    # Full technical report with analysis
├── Ans 1.png               # CLI client screenshot
├── wireshark/
│   ├── smtp_port465.pcap   # SMTP packet capture
│   ├── imap_port993.pcap   # IMAP packet capture
│   └── notification_9999.pcap  # TCP notification capture
└── README.md               # This file
```

## 🖥️ **Installation & Quick Start**

### Prerequisites
- Python 3.8+
- Wireshark (for packet analysis)
- smtp4dev or mail.tm account (for testing)

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/mailflow-email-client.git
cd mailflow-email-client
```

### 2. Install dependencies
```bash
pip install plyer
```

> **Note**: `smtplib`, `imaplib`, `tkinter`, and `ssl` are part of Python's standard library — no additional installation needed!

### 3. Start the Notification Server
```bash
python server.py
```

### 4. Launch the Email Client
```bash
python mail_client.py
```

## 🎮 **How to Use**

### GUI Interface

The application provides a **two-tab interface**:

#### 📤 Send Email Tab
1. Enter **SMTP Server** (e.g., `localhost` or `smtp.gmail.com`)
2. Enter **SMTP Port** (`465` for SSL, `587` for STARTTLS)
3. Enter **Username** and **Password**
4. Fill in **To**, **Subject**, and **Body**
5. Click **Send Email**

#### 📥 Read Last Email Tab
1. Enter **IMAP Server** (e.g., `localhost` or `imap.gmail.com`)
2. Enter **IMAP Port** (`993` for SSL)
3. Enter **Username** and **Password**
4. Click **Read Last Email**

### CLI Version
```bash
python smtp_client.py
```
```
Simple Email Client
1. Send Email (SMTP)
2. Read Last Email (IMAP)
3. Exit
Enter Your Choice: 
```

## 📡 **Notification Server**

The TCP Notification Server runs on **port 9999** and receives status messages:

```python
# server.py
HOST = "127.0.0.1"
PORT = 9999

# Listens for messages like:
# "Email Sent Successfully"
# "Email Received Successfully"
# "Email Sending Failed"
```

**Start the server before using the email client** to receive real-time notifications.

## 🔒 **Security Features**

| Protocol | Port | Security | Method |
|----------|------|----------|--------|
| SMTP | 465 | SSL | `SMTP_SSL` |
| SMTP | 587 | TLS | `STARTTLS` |
| IMAP | 993 | SSL | `IMAP4_SSL` |

```python
# SSL Connection (Port 465)
with smtplib.SMTP_SSL(smtp_server, smtp_port, context=ssl.create_default_context()) as server:
    server.login(username, password)
    server.send_message(message)

# STARTTLS Connection (Port 587)
with smtplib.SMTP(smtp_server, smtp_port) as server:
    server.starttls(context=ssl.create_default_context())
    server.login(username, password)
    server.send_message(message)
```

## 📊 **Wireshark Packet Analysis**

### Required Filters

```bash
# SMTP Traffic
tcp.port == 465 or tcp.port == 587

# IMAP Traffic
tcp.port == 993

# Notification Server Traffic
tcp.port == 9999
```

### Performance Measurements

| Operation | Time (s) | Packets | Bytes | Throughput (B/s) |
|-----------|----------|---------|-------|------------------|
| **SMTP Send** | ~0.033 | 48 (25→, 23←) | 6,028 | ~182,667 |
| **IMAP Fetch** | ~2.01 | 57 (29→, 28←) | 4,627 | ~2,302 |
| **Notification TCP** | ~0.00015 | 10 (5→, 5←) | 500 | ~3,333,333 |

### Captured Packets Include

- ✅ **TCP 3-Way Handshake** (SYN, SYN/ACK, ACK)
- ✅ **SMTP Packets** (LOGIN, MAIL FROM, RCPT TO, DATA)
- ✅ **IMAP Packets** (LOGIN, SELECT, FETCH)
- ✅ **TCP Notification Messages**
- ✅ **TLS Encrypted Payloads**

## 🔔 **Push Notifications**

Desktop notifications are sent for every operation:

| Event | Notification Message |
|-------|---------------------|
| Email Sent | "Email Sent Successfully" |
| Email Received | "Email Received Successfully" |
| Send Failed | "Email Sending Failed" |

```python
from plyer import notification

notification.notify(
    title="Simple Email Client",
    message="Email Sent Successfully",
    timeout=5
)
```

## 🧪 **Testing with smtp4dev**

For safe local testing without real email accounts:

1. Download and run **smtp4dev**
2. Use `localhost` as server address
3. Use port `465` (SMTP) and `993` (IMAP)
4. Use any username/password combination
5. All emails are captured locally — no external sending!

## 🧠 **Networking Concepts Covered**

- **SMTP Protocol** — Simple Mail Transfer Protocol
- **IMAP Protocol** — Internet Message Access Protocol
- **TCP/IP Sockets** — Connection-oriented communication
- **SSL/TLS Encryption** — Secure transport layer
- **Multi-Threading** — Concurrent client handling
- **Wireshark Analysis** — Packet inspection and filtering
- **Performance Metrics** — Latency, throughput, packet counting
- **Error Handling** — Exception management in network apps
- **GUI Development** — tkinter event-driven programming

## 🤝 **Contributing**

We welcome contributions! Possible improvements:

- 📎 **Attachment Support** — Add file upload/download
- 📬 **Full Inbox View** — List all emails, not just latest
- 🎨 **Modern UI** — Migrate to PyQt or web-based interface
- 🔐 **OAuth2** — Support Gmail/Microsoft OAuth authentication
- 📱 **Mobile App** — Build companion mobile application
- 🧪 **Unit Tests** — Add pytest test suite
- 📦 **Docker** — Containerize the application
- 🌐 **Web Interface** — Flask/FastAPI web version

## 👥 **Team**

**Alexandria National University — Faculty of Computing and Data Science**

| Name | ID |
|------|-----|
| Angie Ahmed Ali | 2305450 |
| Marina Ashraf Mikhail | 2305264 |
| Haitham Mohamed Magdy | 2305323 |
| Mohamed Ibrahim Hussein | 2305026 |

**Instructors**: Dr. Mohamed Rezk & Dr. Ahmed Eltrass  
**Teaching Assistants**: Eng. Ahmed Ashraf / Eng. Miar Mamdouh / Eng. Salma Magdy

## 📚 **Course Information**

- **Course**: Computer Networks (00207N)
- **Project**: Fall 2025
- **Institution**: Alexandria National University

## 📜 **License**

This project is licensed under the **MIT License** — free to use for education, research, and commercial purposes.

---

⭐ **Star this repo if you found it helpful!**
