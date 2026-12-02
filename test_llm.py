import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

try:
    response = client.chat.completions.create(
        model="gemma-4-31b-it",
        messages=[{"role": "user", "content": "Say hello in one short sentence."}],
    )
    print("SUCCESS:", response.choices[0].message.content)
except Exception as e:
    print("ERROR DETAIL:", getattr(e, "body", e))