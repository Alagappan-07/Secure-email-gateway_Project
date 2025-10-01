#!/usr/bin/env python3
import asyncio
from aiosmtpd.controller import Controller

PORT = 1026  # seg1 port
LOGFILE = "seg1.log"
BLACKLIST_FILE = "blacklist.txt"
BLOCK_EXTS = [".exe", ".bat"]

# load blacklist
with open(BLACKLIST_FILE) as f:
    BLACKLIST = [line.strip() for line in f]

class SEGHandler:
    async def handle_DATA(self, server, session, envelope):
        mailfrom = envelope.mail_from
        rcpttos = envelope.rcpt_tos
        data = envelope.content.decode()  # bytes -> str

        # check attachments
        for ext in BLOCK_EXTS:
            if ext in data.lower():
                with open(LOGFILE, "a") as f:
                    f.write(f"Blocked mail from {mailfrom} (bad attachment)\n")
                return "550 Blocked attachment"

        # check blacklisted domains
        for domain in BLACKLIST:
            if domain in data.lower():
                with open(LOGFILE, "a") as f:
                    f.write(f"Blocked mail from {mailfrom} (blacklisted domain)\n")
                return "550 Blocked blacklisted domain"

        # accepted mail
        with open(LOGFILE, "a") as f:
            f.write(f"Accepted mail from {mailfrom} to {rcpttos}\n")
        return "250 OK"

async def main():
    handler = SEGHandler()
    controller = Controller(handler, hostname='127.0.0.1', port=PORT)
    controller.start()
    print(f"SEG running on port {PORT}... (press Ctrl+C to stop)")

    try:
        # Keep running indefinitely
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        controller.stop()
        print("SEG stopped.")

if __name__ == "__main__":
    asyncio.run(main())
