import csv
import os
import json
import requests
from dotenv import load_dotenv

URL = "https://openrouter.ai/api/v1/chat/completions"


def main():
    load_dotenv()

    key = os.getenv("OPEN_ROUTER_KEY")
    assert key is not None, "OPEN_ROUTER_KEY не найден в .env"

    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    }

    system_message = {
        "role": "system",
        "content": (
            "You are an analyst. Your task is to analyze user reviews. "
            "Return only JSON with review_tone and review_theme. "
            "review_tone must be one of: positive, negative, neutral."
        ),
    }

    response_format = {
        "type": "json_schema",
        "json_schema": {
            "name": "review_analysis",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "review_tone": {
                        "type": "string",
                        "enum": ["negative", "neutral", "positive"],
                    },
                    "review_theme": {
                        "type": "string",
                        "description": "General summarize review and give a show theme",
                    },
                },
                "required": ["review_tone", "review_theme"],
                "additionalProperties": False,
            },
        },
    }
    results = []
    with open("input.csv", newline="", encoding="utf-8") as csvf:
        titles = csvf.readline().strip().split(",")

        assert titles[0] == "Rating"
        assert titles[1] == "Text"
        assert len(titles) == 2

        review_reader = csv.reader(csvf)

        for rev_rating, rev_text in review_reader:
            rev_rating = int(rev_rating)

            assert 1 <= rev_rating <= 5

            if len(rev_text) == 0:
                continue

            user_message = {
                "role": "user",
                "content": f"Review rating: {rev_rating}\nReview text: {rev_text}",
            }

            payload = {
                "model": "openrouter/free",
                "messages": [
                    system_message,
                    user_message,
                ],
                "response_format": response_format,
                "provider": {
                    "require_parameters": True,
                },
            }

            response = requests.post(
                URL,
                headers=headers,
                json=payload,
                timeout=15,
            )

            if response.status_code != 200:
                print("OpenRouter error:")
                print(response.status_code)
                print(response.text)
                continue

            data = response.json()
            content = data["choices"][0]["message"]["content"]

            if content is None:
                print("Empty content")

            result = json.loads(content)

            results.append({"rating": rev_rating, "text": rev_text, "analysis": result})

    with open("output.json", "w", encoding="utf-8") as jsonf:
        json.dump(results, jsonf)


main()
