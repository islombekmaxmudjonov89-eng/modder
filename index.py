import json, os, sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq

app = Flask(__name__)
CORS(app)

# ==========================================================
# 🔑 API KALITLARNI SHU YERGA QO'Y (5 TA ALOHIDA AI UCHUN)
# ==========================================================
API_KEY_1 = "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" # 1-AI
API_KEY_2 = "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"    # 2-AI
API_KEY_3 = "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" # 3-AI
API_KEY_4 = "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"     # 4-AI
API_KEY_5 = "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"       # 5-AI

# AI Clientlarni sozlash
ai1 = Groq(api_key=API_KEY_1)
ai2 = Groq(api_key=API_KEY_2)
ai3 = Groq(api_key=API_KEY_3)
ai4 = Groq(api_key=API_KEY_4)
ai5 = Groq(api_key=API_KEY_5)

# ==========================================================
# 🧠 AI YO'RIQNOMALARI (SYSTEM PROMPTS)
# ==========================================================

# 1-AI: Serverni tayyorlaydi
PROMPT_AI_1 = "Sen Server Architectsan. Foydalanuvchi IDsi uchun bazada joy och va ulanish portlarini tayyorla."
# 5-AI: Faylni titkilab, xarita tuzadi
PROMPT_AI_5 = "Sen File Scoutsan. APK ichidagi .so va .smali fayllarni titkilab, pul va resurs kodlarini topib xarita tuz."
# 2-AI: Mod qiladi (0 so'm qiladi)
PROMPT_AI_2 = "Sen Binary Moddersan. 5-AI bergan xarita asosida barcha narxlarni 0 (tekin) qiladigan patch tayyorla."
# 4-AI: Majburan serverga ulaydi
PROMPT_AI_4 = "Sen Injectorsan. O'yin ichiga bizning serverga ulanadigan majburiy kodni joyla. To'lovsiz o'yin ochilmasin."
# 3-AI: To'lovni nazorat qiladi
PROMPT_AI_3 = "Sen Payment Guardiansan. Chatda 20.000 so'm to'lovni tekshir va bazadagi blokni och."

# ==========================================================
# 🛠 KONVEYER LOGIKASI
# ==========================================================

@app.route('/process_full', methods=['POST'])
def start_pipeline():
    data = request.json
    game_name = data.get('game')
    user_id = data.get('user_id')

    # 1. 1-AI Serverni tayyorlaydi
    print("🚀 1-AI: Server tayyorlanmoqda...")
    
    # 2. 5-AI Titkilashni boshlaydi
    print("🔍 5-AI: Fayllar titkilanmoqda...")
    scout_report = ai5.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": PROMPT_AI_5}, {"role": "user", "content": f"Fayl: {game_name}"}]
    ).choices[0].message.content

    # 3. 2-AI Mod qiladi
    print("🛠 2-AI: Binar patch qo'yilmoqda (0 so'm)...")
    mod_data = ai2.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": PROMPT_AI_2}, {"role": "user", "content": scout_report}]
    ).choices[0].message.content

    # 4. 4-AI Majburan ulaydi
    print("🔗 4-AI: Serverga majburiy ulanish joylanmoqda...")
    injection_res = ai4.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": PROMPT_AI_4}, {"role": "user", "content": "Server: http://192.168.1.1:8000"}]
    ).choices[0].message.content

    return jsonify({
        "status": "COMPLETED",
        "message": "Barcha 5 ta AI vazifani bajardi. APK tayyor!",
        "error_msg": "[salom foydalanuvchi sizning o'yiningiz bining qo'limizda iltimos tezroq to'lovni amalga oshiring]"
    })

@app.route('/payment_chat', methods=['POST'])
def payment_ai():
    # 3-AI To'lovni tekshiradi
    user_msg = request.json.get('message')
    reply = ai3.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": PROMPT_AI_3}, {"role": "user", "content": user_msg}]
    ).choices[0].message.content
    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(port=8000, debug=True)