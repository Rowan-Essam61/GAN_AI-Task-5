
from llm import get_response

messages = []

# First message
messages.append({
    "role": "user",
    "content": "My favorite programming language is Python."
})

answer = get_response(
    messages,
    "You are a helpful assistant."
)

messages.append({
    "role": "assistant",
    "content": answer
})

print("First response:", answer)

# Second message
messages.append({
    "role": "user",
    "content": "What is my favorite programming language?"
})

answer = get_response(
    messages,
    "You are a helpful assistant."
)

print("Second response:", answer)
