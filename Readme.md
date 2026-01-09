# 🧠 Web Scraping Question Answering Bot (Hugging Face)

A console-based chatbot that scrapes any public website and answers user questions using Hugging Face’s free Inference API. This project provides a powerful AI assistant without the need for OpenAI or any paid API subscriptions.

## 🚀 Features
* 🌐 **Live Web Scraping:** Extracts clean content from any public URL using `BeautifulSoup`.
* 🤖 **AI-Powered QA:** Answers questions based on site content using the `deepset/roberta-base-squad2` model.
* 🆓 **Totally Free:** Utilizes the Hugging Face free Inference API tier.
* 🖥️ **Console Interface:** Simple, interactive CLI for quick research and testing.
* 🔐 **Secure:** API keys are handled safely via `.env` files.
* 🧪 **Debug-Friendly:** Includes status and response logs to monitor the scraping and AI process.

---

## 🛠️ Tech Stack
* **Python 3.9+**
* **Requests:** For fetching website data and API communication.
* **BeautifulSoup4:** For parsing and cleaning HTML content.
* **Hugging Face Inference API:** To run AI models in the cloud.
* **deepset/roberta-base-squad2:** A specialized Question-Answering model.

---

## 🔑 Prerequisites
* Python 3.9 or higher.
* A Hugging Face account.
* An active internet connection.

### 🔐 Hugging Face API Setup
1.  Go to 👉 [huggingface.co](https://huggingface.co/)
2.  **Login** → **Settings** → **Access Tokens**.
3.  Create a **Read** token.
4.  Copy the token for the next step.

---

## 📦 Installation

1️⃣ **Create a virtual environment (Recommended)**
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

2️⃣ Install dependencies
pip install requests beautifulsoup4 python-dotenv

3️⃣ Configure Environment Create a file named .env in the project root:
HF_API_KEY=hf_your_token_here

▶️ How to Run
python main.py

Enter a website URL: 'https://en.wikipedia.org/wiki/Adolf_Hitler'

Ask your questions:

You: When was Adolf Hitler born?

You: Who was Adolf Hitler?
Exit: Type exit to end the session.
