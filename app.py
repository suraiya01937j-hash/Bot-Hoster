from flask import Flask, render_template, request
import threading
import os

app = Flask(__name__)

def run_bot(bot_code):
    try:
        exec(bot_code)
    except Exception as e:
        print(f"Error: {e}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/deploy', methods=['POST'])
def deploy():
    code = request.form.get('code')
    # নতুন থ্রেডে বোট রান করা যাতে ওয়েবসাইট হ্যাং না হয়
    threading.Thread(target=run_bot, args=(code,)).start()
    return "বোট সফলভাবে চালু হয়েছে! (বোটটি লাইভ রাখতে সাইটটি রিফ্রেশ করবেন না)"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)