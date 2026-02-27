from llama_cpp import Llama

# 1. モデルのロード
llm = Llama(
    model_path="./model/Llama-3.1-8B.Q4_K_M.gguf",
    n_ctx=2048,
    verbose=False  # ログ出力を抑制して結果を見やすくする
)

# テスト用の質問
contents = [
    "自己紹介をお願いします。",
    "バグが直りません。どうすればいいですか？",
    "レビューをお願いします。"
]

# 2. 推論の実行
for i, content in enumerate(contents, 1):
    # 質問を表示
    print(f"\n=== 質問 {i}: {content} ===")
    
    response = llm.create_chat_completion(
        messages=[
            {"role": "user", "content": content}
        ]
    )
    
    answer = response['choices'][0]['message']['content']
    print(answer)