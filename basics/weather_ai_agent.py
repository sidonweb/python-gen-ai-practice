from openai import OpenAI
from dotenv import load_dotenv
import requests
import json

load_dotenv()
client = OpenAI()

# ---------------- TOOL ----------------
def get_weather_full(location):
    url = f"https://wttr.in/{location}"
    try:
        res = requests.get(url)
        if res.status_code == 200:
            return res.text
    except:
        pass
    return "Unable to fetch weather data"


# ---------------- TOOL DEFINITION ----------------
tools = [
    {  
        "type": "function",
        "name": "get_weather_full",        # name at top level
        "description": "Get full ASCII weather report for a location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City or place name"
                }
            },
            "required": ["location"]
        }
    }
]

# ---------------- SYSTEM PROMPT ----------------
SYSTEM_PROMPT = """You are a weather assistant.

When user asks about weather:
- Extract location
- Call get_weather_full tool
- Return the EXACT tool output as plain text, unchanged
- Do NOT summarize, reformat, or add any commentary
"""

# ---------------- LOOP ----------------
while True:
    user_query = input("\nAsk weather (or type exit): ")

    if user_query.lower() == "exit":
        break

    # Step 1: Ask model what to do
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query}
        ],
        tools=tools
    )

    # Step 2: Find tool call in response  <-- now correctly inside the loop
    tool_call = None
    for item in response.output:
        if item.type == "function_call":
            tool_call = item
            break

    if tool_call:
        args = json.loads(tool_call.arguments)
        location = args.get("location")

        result = get_weather_full(location)

        # Step 3: Send full conversation history + tool result  <-- fixed context
        final_response = client.responses.create(
            model="gpt-4.1-mini",
            input=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_query},
                tool_call,                                    # assistant's tool call
                {
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": result
                }
            ]
        )

        print(final_response.output_text)