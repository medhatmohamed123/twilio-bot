Twilio WhatsApp Auto Reply Bot
------------------------------
1. ارفع المشروع على موقع render.com
2. اختار:
   - Environment: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: gunicorn app:app
3. بعد التشغيل، خذ رابط السيرفر وضعه فى Twilio Sandbox
   Example:
   https://yourbot.onrender.com/whatsapp
4. جرب ترسل رسالة "مرحبا" على رقم Twilio التجريبى وشوف الرد.
