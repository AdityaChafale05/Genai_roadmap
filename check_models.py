
import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

api_key = os.getenv("api_groq")

url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    models = data["data"]

    print(f"\nTotal Models Available: {len(models)}\n")

    headers = [
        "No.",
        "Model ID",
        "Provider",
        "Context Window",
        "Max Output Tokens",
        "Active",
    ]

    print(
        f"{headers[0]:<5}"
        f"{headers[1]:<43}"
        f"{headers[2]:<17}"
        f"{headers[3]:<18}"
        f"{headers[4]:<20}"
        f"{headers[5]:<10}"
    )

    print("-" * 125)

    for index, model in enumerate(models, start=1):
        context = model.get("context_window", "N/A")
        max_output = model.get("max_completion_tokens", "N/A")
        active = model.get("active", "N/A")

        print(
            f"{index:<5}"
            f"{model.get('id', 'N/A'):<43}"
            f"{model.get('owned_by', 'N/A'):<17}"
            f"{context!s:<18}"
            f"{max_output!s:<20}"
            f"{str(active):<10}"
        )

else:
    print("Error:", response.status_code)
    print(response.json())
