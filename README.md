# Mini Secure Email Gateway (SEG) Project

This is a **simple, beginner-to-intermediate project** simulating a Secure Email Gateway (SEG) with a **load balancer** and **real-time monitoring**. It is designed to run on **macOS** using Python 3. No complicated dependencies — just Python and a virtual environment.

---

## **Project Overview**

The project demonstrates:

1. **Secure Email Gateway (SEG)**
   - Receives emails via SMTP using Python’s `aiosmtpd`.
   - Blocks emails with **blacklisted domains** or **malicious attachments** (`.exe`, `.bat`).
   - Logs all emails (accepted or blocked) in `seg1.log` and `seg2.log`.

2. **Load Balancer**
   - Distributes incoming emails between two SEG instances in **round-robin** fashion.
   - Ensures no single SEG instance is overloaded.
   - Properly uses **SMTP protocol** to communicate with SEG servers.

3. **Real-time Monitoring**
   - Counts total emails processed by each SEG.
   - Displays live updates every 5 seconds.
   - Simple but effective for understanding email flow and blocked emails.

---

## **Setup Instructions**

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd mini_seg
