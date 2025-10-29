from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def reply_whatsapp():
    incoming_msg = request.values.get('Body', '').lower()
    resp = MessagingResponse()
    msg = resp.message()

    if any(word in incoming_msg for word in ["مرحبا", "السلام", "هاي", "hello", "hi"]):
        msg.body("👋 أهلاً وسهلاً بك! كيف يمكنني مساعدتك اليوم؟ 😊")

    elif any(word in incoming_msg for word in ["قائمة", "menu", "list"]):
        msg.body("📋 القائمة:\n1️⃣ وجبات\n2️⃣ حلويات\n3️⃣ مشروبات")

    elif any(word in incoming_msg for word in ["سعر", "الأسعار", "price"]):
        msg.body("💰 الأسعار تبدأ من 50 جنيه حتى 150 جنيه حسب الطلب.")

    else:
        msg.body("🤖 لم أفهم رسالتك.\nاكتب (قائمة) لعرض الخيارات أو (مرحبا) للترحيب.")

    return str(resp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
