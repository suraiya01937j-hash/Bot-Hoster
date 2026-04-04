import os
import threading
from flask import Flask, render_template, request

app = Flask(__name__)

# বোট রান করার ফাংশন
def start_bot(user_code):
    try:
        # ইউজারের দেওয়া পাইথন কোড রান করবে
        exec(user_code, {})
    except Exception as e:
        print(f"Error starting bot: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/deploy', methods=['POST'])
def deploy():
    user_code = request.form.get('code')
    if user_code:
        # নতুন থ্রেডে বোটটি রান করা হচ্ছে যাতে ওয়েবসাইট হ্যাং না হয়
        thread = threading.Thread(target=start_bot, args=(user_code,))
        thread.start()
        return "Bot Deployment Started! Check your Telegram."
    return "No code provided!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
