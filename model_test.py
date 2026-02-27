from llama_cpp import Llama

# 1. モデルのロード
llm = Llama(
    model_path="./model/Llama-3.1-8B.Q4_K_M.gguf",
    n_ctx=2048,
    verbose=False  # ログ出力を抑制して結果を見やすくする
)

# 2. 推論の実行
response = llm.create_chat_completion(
    messages=[
        {"role": "user", "content": "自己紹介をお願いします。"}
    ]
)

# 3. 結果の表示
print(response['choices'][0]['message']['content'])