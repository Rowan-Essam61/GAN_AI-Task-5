
import ollama

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": "Hello! Introduce yourself briefly."
        }
    ]
)

print(response["message"]["content"])
