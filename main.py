from openai import OpenAI
from dotenv import load_dotenv
import os
import requests


load_dotenv()

OPENAI_API_KEY = os.getenv("OpenAI_API_KEY")
BASE_URL = os.getenv("Base_url")

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=BASE_URL,
)

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)


    if response.status_code == 200:
        return f"The current weather in {city} is: {response.text}"
    else:
        return "Could not retrieve weather information."

def main():
    user_query = input(">")
    response = client.chat.completions.create(
        model="gemini-3.5-flash",
        messages = [
            {"role": "user", "content": user_query}
        ]
    )

    print(f" Ai: {response.choices[0].message.content}")

print(get_weather("Goa"))