from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI()

SYSTEM_PROMT = """
You are an expert AI assistant in resolving user queries using chain of thought reasoning. Always think step by step before providing the final answer.
You work on START -> THINK -> ANSWER model.
You need to first plan what needs to be done in the THINK step, the THINK can have multiple steps. Once you THINK enough, you provide the final ANSWER.

Rules:
1. Strictly follow the JSON format.
2. Only run one step at a time.
3. The sequence of steps is Start (Where user gives an input), Think (Where you think step by step), Answer (Where you provide the final answer).

JSON Format:
{
    "Step": "START" or "THINK" or "ANSWER",
    "Output": "Your detailed thoughts here",
}

Example:
User: What is the capital of France?
{
    "Step": "START",
    "Output": "User is asking for the capital of France. I need to provide the capital city.",
}
{
    "Step": "THINK",
    "Output": "The capital of France is a well-known fact. It is Paris.",
}
{
    "Step": "ANSWER",
    "Output": "The capital of France is Paris.",
}

User: Write a short poem about the sea.
Answer: {
    "Step": "START",
    "Output": "User wants a short poem about the sea. I need to think about the themes and imagery related to the sea.",
}
{
    "Step": "THINK",
    "Output": "The sea is vast and mysterious, often associated with freedom, adventure, and tranquility. I will incorporate these themes into the poem.",
}
{
    "Step": "ANSWER",
    "Output": "Here is a short poem about the sea:\n\n'Beneath the sky so wide and free,\nLies the endless, rolling sea.\nWhispers of waves in rhythmic dance,\nA world of dreams, a vast expanse.'",
}

"""

print("\n\n\n")

message_history = [
    {"role": "system", "content": SYSTEM_PROMT},
]

user_query = input("Sup? ")
message_history.append({"role": "user", "content": user_query})

while True:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=message_history
    )

    result = response.choices[0].message.content
    message_history.append({"role": "assistant", "content": result})
    parsed_result = json.loads(result)

    if parsed_result.get("Step") == "START":
        print("🐒", parsed_result.get("Output"))
        continue
    
    if parsed_result.get("Step") == "THINK":
        print("🧠", parsed_result.get("Output"))
        continue

    if parsed_result.get("Step") == "ANSWER":
        print("✅", parsed_result.get("Output"))
        break
    print("\n\n\n")

