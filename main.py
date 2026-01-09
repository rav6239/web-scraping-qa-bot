import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers, timeout=20)
    soup = BeautifulSoup(response.text, "html.parser")

    paragraphs = [p.get_text() for p in soup.find_all("p")]
    return " ".join(paragraphs)

def clean_text(text, max_chars=2000):
    text = text.replace("\n", " ").strip()
    return text[:max_chars]

import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")
API_URL = "https://router.huggingface.co/hf-inference/models/deepset/roberta-base-squad2"

headers = {
    "Authorization": f"Bearer {HF_API_KEY}"
}

def ask_huggingface(context, question):
    payload = {
        "inputs": {
            "question": question,
            "context": context
        }
    }

    print("\n--- HF REQUEST SENT ---")
    response = requests.post(API_URL, headers=headers, json=payload, timeout=60)

    print("STATUS CODE:", response.status_code)
    print("RAW RESPONSE:", response.text[:300])

    if response.status_code != 200:
        return f"HF HTTP Error {response.status_code}"

    try:
        result = response.json()
    except:
        return "Response is NOT JSON"

    if "answer" in result:
        return result["answer"]

    if "error" in result:
        return f"HF Error: {result['error']}"

    return "No answer found"


def main():
    url = input("Enter website URL: ")

    print("Scraping website...")
    raw_text = scrape_website(url)
    context = clean_text(raw_text)

    print("\nChatbot ready! Type 'exit' to quit.\n")

    while True:
        question = input("You: ")
        if question.lower() == "exit":
            break

        answer = ask_huggingface(context, question)
        print("Bot:", answer)


if __name__ == "__main__":
    main()