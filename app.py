import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from supabase import create_client, Client

# تحميل المتغيرات من ملف .env إن وجد
load_dotenv()

app = Flask(__name__)

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/events')
def events():
    return render_template('events.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/contact', methods=['POST'])
def save_message():
    data = request.get_json()
    
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    message = data.get('message', '').strip()

    # الشرط الأساسي في المطلوب: رفض الرسائل الفاضية
    if not message:
        return jsonify({"status": "error", "message": "Message cannot be empty!"}), 400

    if not name:
        name = "Anonymous Student"

    try:
        supabase.table("messages").insert({
            "name": name,
            "email": email,
            "message": message
        }).execute()
        return jsonify({"status": "success", "message": "Message saved successfully!"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)