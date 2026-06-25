import socket
import threading
from flask import Flask, jsonify, render_template_string
import logging

app = Flask(__name__)

current_answer = "まだ解答がありません。PCで問題を囲んでください。"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AAS</title>
    <style>
        body { font-family: 'Helvetica Neue', Arial, sans-serif; padding: 20px; background-color: #f4f7f6; color: #333; }
        .container { max-width: 800px; margin: 0 auto; background: #fff; padding: 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); }
        h1 { font-size: 1.4rem; text-align: center; color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
        #answer { white-space: pre-wrap; font-size: 1.2rem; margin-top: 20px; background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 5px solid #3498db; line-height: 1.6; min-height: 100px; }
        .status { text-align: center; font-size: 0.9rem; color: #7f8c8d; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>AAS</h1>
        <div id="answer">読込中...</div>
        <div class="status">PCと通信中... (自動更新)</div>
    </div>
    <script>
        // 2秒に1回、PCから最新の解答を取得して画面を書き換える（ページのリロード不要）
        async function fetchAnswer() {
            try {
                let response = await fetch('/api/answer');
                let data = await response.json();
                document.getElementById('answer').innerText = data.answer;
            } catch (e) {
                console.error("通信エラー:", e);
            }
        }
        setInterval(fetchAnswer, 2000); 
        fetchAnswer();
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/answer')
def api_answer():
    return jsonify({"answer": current_answer})

def update_answer(new_answer):
    """メインプログラムから新しい解答を受け取るための関数"""
    global current_answer
    current_answer = new_answer

def run_flask():
    """Flaskサーバーを起動（余計なログは非表示）"""
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.ERROR)
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

def get_local_ip():
    """このPCのローカルIPアドレス（192.168.x.xなど）を自動取得する"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def start_server():
    """バックグラウンドでWebサーバーを起動し、スマホ用URLを表示する"""
    ip = get_local_ip()
    print(f"\n=======================================================")
    print(f"📱 スマホのブラウザから以下のURLにアクセスしてください:")
    print(f"👉 http://{ip}:5000")
    print(f"=======================================================\n")
    
    thread = threading.Thread(target=run_flask, daemon=True)
    thread.start()