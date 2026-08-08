import os
import requests
from dotenv import load_dotenv
from flask import Flask, request, jsonify, send_from_directory

load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"

app = Flask(__name__)


def ask_gemini(prompt: str) -> str:
    response = requests.post(
        GEMINI_URL,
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


def build_saju_prompt(name: str, birth_date: str, birth_time: str, gender: str) -> str:
    # TODO: 실제 사주팔자(연/월/일/시주, 오행, 십신 등) 계산 로직을 여기에 추가하고
    # 계산된 결과를 프롬프트에 포함시킬 것. 지금은 입력값만 그대로 전달하는 임시 버전.
    return (
        f"이름: {name}, 생년월일: {birth_date}, 태어난 시간: {birth_time or '모름'}, "
        f"성별: {gender}. 이 사람의 사주를 간단히 봐줘."
    )


@app.route("/")
def index():
    return send_from_directory(".", "saju.html")


@app.route("/api/saju", methods=["POST"])
def saju():
    body = request.get_json()
    prompt = build_saju_prompt(
        name=body.get("name", ""),
        birth_date=body.get("birthDate", ""),
        birth_time=body.get("birthTime", ""),
        gender=body.get("gender", ""),
    )
    result = ask_gemini(prompt)
    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
