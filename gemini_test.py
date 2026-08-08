import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY")
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"

def ask_gemini(prompt: str) -> str:
    response = requests.post(
        URL,
        headers={
            "x-goog-api-key": API_KEY,
            "Content-Type": "application/json",
        },
        json={
            "model": "gemini-3.5-flash",
            "input": prompt,
        },
    )
    response.raise_for_status()
    data = response.json()
    for step in data["steps"]:
        if step.get("type") == "model_output":
            return step["content"][0]["text"]
    raise ValueError("model_output 단계를 찾지 못했습니다.")


if __name__ == "__main__":
    answer = ask_gemini("Explain how AI works in a few words")
    print(answer)
