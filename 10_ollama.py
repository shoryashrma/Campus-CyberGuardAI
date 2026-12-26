import requests
url = "http://localhost:11434/api/chat"
model = "qwen3:1.7b"
notice = "pay 500 rupees to a private account to get a placement opportunity"
prediction = "review"

probability = 0.87  # Example probability value
prompt = f"""
You are CyberGuard, a campus notice explanation assistant.

Original Notice: {notice}

ML Prediction: {prediction}

Review Probability: {probability * 100}%

Explain:
1. Why this notice needs attention.
2. What warning signs are present.
3. What action should the student take.

Do not change the ML prediction.
Give a short explanation in simple language.
"""

response = requests.post(
    url,
    json={
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt + " /no_think"
            }
        ],
        "stream": False
    },
    timeout=120
)

response.raise_for_status()
result = response.json()["message"]["content"]
print(result)