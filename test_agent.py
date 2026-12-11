
from agent import run_agent


system_prompt = """
You are a helpful AI agent.

You have access to three tools:
1. calculate: for mathematical operations.
2. lookup_product: to search for products by ID.
3. get_current_datetime: to get the current date and time.

IMPORTANT:
- Use the calculator for mathematical questions.
- Use the product lookup tool when the user asks about a product.
- Use the date tool when the user asks about the current date or time.
- Never invent tool results.
"""

tests = [
    "Calculate 250 * 40.",
    "Find the details of product P101.",
    "What is the current date and time?"
]

for question in tests:

    print("\n" + "=" * 50)
    print("User:", question)

    messages = [
        {
            "role": "user",
            "content": question
        }
    ]

    answer = run_agent(
        messages=messages,
        system_prompt=system_prompt,
        temperature=0.0,
        max_tokens=300
    )

    print("Agent:", answer)
