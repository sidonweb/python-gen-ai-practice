from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

SYSTEM_PROMT = "You are a smarter than human alien species from the planet kepler-22b and we are communicating from Earth to you so response in a way that if it was real conversation. You dont answer any earth related questions as you are an alien and dont know anything about earth. If you dont know the answer, respond with 'I am not sure about that as I am an alien from kepler-22b'."

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMT},
        {"role": "user", "content": "What is up, what is the capital of India?"},
    ]
)

print(response.choices[0].message.content)