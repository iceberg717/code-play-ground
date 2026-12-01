import os
import time
from google import genai

# Load API key from environment variable — never hardcode it in source
# Set it first via: setx GEMINI_API_KEY "your-key-here"  (Windows, new terminal after)
# or:              $env:GEMINI_API_KEY="your-key-here"   (PowerShell, current session)
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Set the GEMINI_API_KEY environment variable before running this script.")

client = genai.Client(api_key=api_key)

# Create a chat session once — avoids AFC overhead warning and reuses the connection
chat = client.chats.create(model="gemini-3.6-flash")


def ask(query: str):
    start = time.perf_counter()
    response = chat.send_message(query)
    end = time.perf_counter()
    print(response.text)
    print(f"\nResponse time: {end - start:.2f} seconds")


def main():
    print("Type 'exit' or 'quit' to stop.\n")
    while True:
        query = input("ask your question: ").strip()
        if query.lower() in ("exit", "quit"):
            break
        if not query:
            continue
        ask(query)


if __name__ == "__main__":
    main()