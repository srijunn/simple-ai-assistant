from openai import OpenAI

client = OpenAI(
    base_url = "http://127.0.0.1:11434/v1", #ollama serve
    api_key = "dummy_key"
)

response = client.chat.completions.create(
    model = "qwen3:4b",
    messages = [
        {
            "role":"user",
            "content":"Hello, how are you?"
        }
    ]
)

print("LLM Response:")
print(response.choices[0].message.content)