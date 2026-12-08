
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID")

API = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(chat_id, text, keyboard=None):
    data = {
        "chat_id": chat_id,
        "text": text
    }
    if keyboard:
        data["reply_markup"] = keyboard

    requests.post(f"{API}/sendMessage", json=data, timeout=15)

@app.route("/", methods=["GET"])
def home():
    return "URBAN STYLE Bot is running!"

@app.route("/telegram-webhook", methods=["POST"])
def webhook():
    update = request.get_json(silent=True) or {}
    message = update.get("message", {})

    if not message:
        return jsonify({"ok": True})

    chat_id = message["chat"]["id"]
    user = message.get("from", {})
    text = message.get("text", "")

    keyboard = {
        "keyboard": [
            [{"text": "🛍 محصولات"}, {"text": "💬 پشتیبانی"}],
            [{"text": "📦 پیگیری سفارش"}, {"text": "📞 ارتباط با ما"}]
        ],
        "resize_keyboard": True
    }

    if text.startswith("/start"):
        send_message(
            chat_id,
            "سلام! 🌟 به URBAN STYLE خوش آمدید.\n\n"
            "فروشگاه آنلاین پوشاک و استایل شما.\n"
            "چطور می‌توانیم کمکتان کنیم؟",
            keyboard
        )

    elif text == "🛍 محصولات":
        send_message(chat_id, "برای مشاهده محصولات و دریافت راهنمای خرید با پشتیبانی در ارتباط باشید.")

    elif text == "💬 پشتیبانی":
        send_message(chat_id, "پیام خود را بنویسید تا تیم پشتیبانی بررسی کند.")

    elif text == "📦 پیگیری سفارش":
        send_message(chat_id, "لطفاً شماره سفارش خود را ارسال کنید.")

    elif text == "📞 ارتباط با ما":
        send_message(chat_id, "پیام شما برای ارتباط با تیم URBAN STYLE دریافت می‌شود.")

    else:
        send_message(chat_id, "پیام شما دریافت شد ❤️ تیم URBAN STYLE به‌زودی پاسخ می‌دهد.")

    if ADMIN_CHAT_ID:
        name = user.get("first_name", "مشتری")
        username = user.get("username", "ندارد")
        send_message(
            ADMIN_CHAT_ID,
            f"📩 پیام جدید مشتری\nنام: {name}\n"
            f"شناسه کاربری: {username}\n"
            f"متن پیام: {text}"
        )

    return jsonify({"ok": True})

if BOT_TOKEN and os.environ.get("RENDER_EXTERNAL_URL"):
    webhook_url = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")
    requests.post(
        f"{API}/setWebhook",
        json={"url": webhook_url + "/telegram-webhook"},
        timeout=15
    )
