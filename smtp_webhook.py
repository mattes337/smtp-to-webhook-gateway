import asyncio
import email
import json
import aiohttp
import os
from aiosmtpd.controller import Controller

# Configuration from environment variables
WEBHOOK_URL = os.environ.get('WEBHOOK_URL')
SMTP_PORT = int(os.environ.get('SMTP_PORT', 25))
BASIC_AUTH_USER = os.environ.get('BASIC_AUTH_USER')
BASIC_AUTH_PASS = os.environ.get('BASIC_AUTH_PASS')
AUTH_HEADER = os.environ.get('AUTH_HEADER')

def get_email_body(message):
    """Extracts the body from an email message."""
    if message.is_multipart():
        for part in message.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))

            if content_type == "text/plain" and "attachment" not in content_disposition:
                return part.get_payload(decode=True).decode('utf-8', errors='ignore')
    else:
        return message.get_payload(decode=True).decode('utf-8', errors='ignore')
    return ""

class WebhookHandler:
    async def handle_DATA(self, server, session, envelope):
        print(f"Received email from: {envelope.mail_from}")
        print(f"To: {envelope.rcpt_tos}")

        message = email.message_from_bytes(envelope.content)

        body = get_email_body(message)

        data = {
            'from': message.get('From'),
            'to': ', '.join(envelope.rcpt_tos),
            'subject': message.get('Subject'),
            'body': body,
            'raw': envelope.content.decode('utf-8', errors='ignore')
        }

        headers = {}
        auth = None

        if AUTH_HEADER:
            headers['Authorization'] = AUTH_HEADER
        elif BASIC_AUTH_USER and BASIC_AUTH_PASS:
            auth = aiohttp.BasicAuth(BASIC_AUTH_USER, BASIC_AUTH_PASS)


        async with aiohttp.ClientSession() as http_session:
            try:
                async with http_session.post(WEBHOOK_URL, json=data, headers=headers, auth=auth) as response:
                    response.raise_for_status()
                    print(f"Webhook response status: {response.status}")
            except aiohttp.ClientError as e:
                print(f"Error posting to webhook: {e}")

        return '250 OK'

async def amain():
    if not WEBHOOK_URL:
        print("WEBHOOK_URL environment variable not set. Exiting.")
        return

    controller = Controller(WebhookHandler(), hostname='0.0.0.0', port=SMTP_PORT)
    print(f"Starting SMTP server on port {SMTP_PORT}")
    controller.start()
    # Keep the server running
    while True:
        await asyncio.sleep(1)

def main():
    try:
        asyncio.run(amain())
    except KeyboardInterrupt:
        print("Server stopped by user.")

if __name__ == '__main__':
    main()
