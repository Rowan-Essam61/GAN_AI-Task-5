
import ollama

from tools import TOOLS, AVAILABLE_FUNCTIONS


MODEL = "llama3.2"


def run_agent(messages, system_prompt, temperature=0.7, max_tokens=500):

    # Create a new message list with the system prompt
    conversation = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    conversation.extend(messages)

    # Maximum number of tool-calling iterations
    max_iterations = 5

    for iteration in range(max_iterations):

        # Ask the model to respond or call a tool
        response = ollama.chat(
            model=MODEL,
            messages=conversation,
            tools=TOOLS,
            options={
                "temperature": temperature,
                "num_predict": max_tokens
            }
        )

        assistant_message = response.message

        # Save the assistant response
        conversation.append(assistant_message)

        # Check if the model requested a tool
        tool_calls = assistant_message.tool_calls

        # If there are no tool calls, return the final answer
        if not tool_calls:
            return assistant_message.content

        # Execute requested tools
        for tool_call in tool_calls:

            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            # Find the requested Python function
            function_to_call = AVAILABLE_FUNCTIONS.get(tool_name)

            if function_to_call is None:
                tool_result = f"Unknown tool: {tool_name}"

            else:
                try:
                    tool_result = function_to_call(**arguments)

                except Exception as error:
                    tool_result = f"Tool execution error: {error}"

            # Send the tool result back to the model
            conversation.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": str(tool_result)
            })

    return "The agent reached the maximum number of tool calls."
