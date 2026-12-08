from http.server import BaseHTTPRequestHandler
import json
import os
import urllib.request


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            update = json.loads(self.rfile.read(length))

            message = update.get("message", {})
            chat = message.get("chat", {})
            chat_id = chat.get("id")
            text = message.get("text", "")

            if chat_id and text:
                if text.startswith("/start"):
                    reply = "سلام! به URBAN STYLE خوش اومدی 👋"
                else:
                    reply = "پیامت دریافت شد ❤️ به‌زودی راهنماییت می‌کنیم."

                token = os.environ.get("TELEGRAM_BOT_TOKEN")
                if not token:
                    raise Exception("Bot token is not configured")

                data = json.dumps({
                    "chat_id": chat_id,
                    "text": reply
                }).encode("utf-8")

                request = urllib.request.Request(
                    f"https://api.telegram.org/bot{token}/sendMessage",
                    data=data,
                    headers={"Content-Type": "application/json"}
                )

                urllib.request.urlopen(request, timeout=10).read()

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")

        except Exception:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(b"Error")
