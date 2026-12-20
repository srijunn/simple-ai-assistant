from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
import json
import os

load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

messages = []

messages.append(
    {
        "role": "system",
        "content":"Act like a kind agent and respond under 20 words"
    }
)

while True:

    user_input = input("\nSrijan: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    response = client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages = messages,
        tools = TOOLS
    )

    msg = response.choices[0].message
    if msg.tool_calls:
        messages.append(msg)

        for tool_calls in msg.tool_calls:
            func_name = tool_calls.function.name
            func_args = json.loads(tool_calls.function.arguments)

            fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
            result = fn(**func_args)

            messages.append({
                "role": "tool",
                "tool_id": "tool_calls.id",
                "content": str(result)
            })

        #2nd call to llm api
        response =client.chat.completions.create(
            model = os.getenv("MODEL"),
            messages = messages,
            tools = TOOLS
        )

        msg = response.choices[0].message

    messages.append(
        {
            "role": "assistant",
            "content": msg.content
        }
    )

    print("Assistant: " + msg.content)