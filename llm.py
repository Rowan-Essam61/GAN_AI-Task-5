
import ollama


def get_response(
    messages,
    system_prompt,
    temperature=0.7,
    max_tokens=500
):
    # Add the system prompt to the conversation
    full_messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Add the complete conversation history
    full_messages.extend(messages)

    # Send the request to Ollama
    response = ollama.chat(
        model="llama3.2",
        messages=full_messages,
        options={
            "temperature": temperature,
            "num_predict": max_tokens
        }
    )

    # Return the assistant's response
    return response.message.content
