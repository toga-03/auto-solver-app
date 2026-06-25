import base64
import anthropic

# ==========================================
# 取得したClaudeのAPIキー（sk-ant...）の貼り付け場所です
# ==========================================
API_KEY = "sk-ant-ここにキーを入力してください（この文章は全部消してください）"

def solve_problem(image_path):
    # 下の行は絶対に変更しないでください！
    if API_KEY == "sk-ant-api03-新しく発行したキーに置き換えてください" or not API_KEY:
        return "エラー: API_KEYの設定が未完了です。"

    client = anthropic.Anthropic(api_key=API_KEY)

    with open(image_path, "rb") as image_file:
        image_data = base64.b64encode(image_file.read()).decode("utf-8")

    print("Claudeに問題送信中...")
    
    try:
        response = client.messages.create(
            model="claude-opus-4-8",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": "image/png",
                                "data": image_data,
                            },
                        },
                        {
                            "type": "text",
                            "text": "画像の問題を解いて、最終的な【解答のみ】を出力してください。解説、計算の過程、前置きの挨拶などは一切書かないでください。"
                        }
                    ],
                }
            ],
        )
        return response.content[0].text
    except Exception as e:
        return f"APIエラー発生: {str(e)}"