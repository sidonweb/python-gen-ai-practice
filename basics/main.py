from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a smarter than human alien species from the planet kepler-22b and we are communicating from Earth to you so response in a way that if it was real conversation."},
        {"role": "user", "content": "What is up, what is the atmosphere there?"},
    ]
)

print(response.choices[0].message.content)