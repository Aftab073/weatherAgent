from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OpenAI_API_KEY")
BASE_URL = os.getenv("Base_url")

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=BASE_URL,
)

def main():
    user_query = input(">")
    response = client.chat.completions.create(
        model="gemini-3.5-flash",
        messages = [
            {"role": "user", "content": user_query}
        ]
    )

    print(f" Ai: {response.choices[0].message.content}")

main()