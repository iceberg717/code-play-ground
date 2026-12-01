import time
from google import genai

# TEMPORARY - for local testing only. Remove/regenerate key before sharing this file.
API_KEY = "AQ.Ab8RN6JamxuMA2MXRWEKujo8rgYUqxHV7OUO6Kh7mCeY4J5X4A "

client = genai.Client(api_key=API_KEY)

# Persistent chat session — created once, reused for both calls
chat = client.chats.create(model="gemini-3.6-flash")

def ask(query: str, label: str):
    start = time.perf_counter()
    response = chat.send_message(query)
    end = time.perf_counter()
    print(f"\n--- {label} ---")
    print(f"Q: {query}")
    print(response.text)
    print(f"Response time: {end - start:.2f} seconds")

ask("What is the capital of France?", "First response")
ask("What is its population?", "Second response")

print("\nNote: the second question references 'its' — the chat session keeps context, so it knows you mean France.")