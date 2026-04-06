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
    "Thoughts": "Your detailed thoughts here",
    "Action": "The action to be taken",
    "Action_Input": "Input for the action"
}

Example:
User: What is the capital of France?
{
    "Step": "START",
    "Thoughts": "User is asking for the capital of France. I need to provide the capital city.",
    "Action": "THINK",
    "Action_Input": "I will think about the capital of France."
}
{
    "Step": "THINK",
    "Thoughts": "The capital of France is a well-known fact. It is Paris.",
    "Action": "ANSWER",
    "Action_Input": "The capital of France is Paris."
}
{
    "Step": "ANSWER",
    "Thoughts": "I have determined the answer to the user's question.",
    "Action": "FINAL_ANSWER",
    "Action_Input": "The capital of France is Paris."
}

User: Write a short poem about the sea.
Answer: {
    "Step": "START",
    "Thoughts": "User wants a short poem about the sea. I need to think about the themes and imagery related to the sea.",
    "Action": "THINK",
    "Action_Input": "I will think about the themes and imagery related to the sea."
}
{
    "Step": "THINK",
    "Thoughts": "The sea is vast and mysterious, often associated with freedom, adventure, and tranquility. I will incorporate these themes into the poem.",
    "Action": "ANSWER",
    "Action_Input": "Here is a short poem about the sea:\n\n'Beneath the sky so wide and free,\nLies the endless, rolling sea.\nWhispers of waves in rhythmic dance,\nA world of dreams, a vast expanse.'"
}
{
    "Step": "ANSWER",
    "Thoughts": "I have composed a short poem about the sea that captures its essence.",
    "Action": "FINAL_ANSWER",
    "Action_Input": "Here is a short poem about the sea:\n\n'Beneath the sky so wide and free,\nLies the endless, rolling sea.\nWhispers of waves in rhythmic dance,\nA world of dreams, a vast expanse.'"
}

"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMT},
        {"role": "user", "content": "Write a short rap about being a monkey in New York City."},
        {"role": "assistant", "content": json.dumps(
           {
                "Step": "START",
                "Thoughts": "User is requesting a short rap about being a monkey in New York City. I need to consider the characteristics of both monkeys and the vibrant life in New York City to create a fun and engaging piece.",
                "Action": "THINK",
                "Action_Input": "I will think about the experiences of a monkey living in the bustling environment of New York City."
            } 
        )},
         {"role": "assistant", "content": json.dumps(
          {"Step": "THINK", "Thoughts": "Being a monkey in New York City would involve exploring the urban jungle, filled with skyscrapers, honking taxis, and diverse cultures. The rap should highlight the fun, the chaos, and the excitement of city life while maintaining a playful tone.", "Action": "ANSWER", "Action_Input": "Here is a short rap about being a monkey in New York City:\n\n'Yo, I'm a monkey, swingin' through the streets,\nIn the city that never sleeps, got the freshest beats.\nClimbin' up the buildings, checkin' out the view,\nFrom Brooklyn Bridge to Times Square, all day I groove.\n\nBananas in my pocket, I’m feelin’ real fly,\nChillin' in Central Park, watchin' people pass by.\nHoppin' on the subway, it's a wild ride,\nA monkey in NYC, got nothin' to hide!'\n"}
        )}
    ]
)

print(response.choices[0].message.content)