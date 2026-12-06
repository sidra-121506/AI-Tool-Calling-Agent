
import os
from dotenv import load_dotenv
from google import genai
from tools import get_product_price


# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY missing. Add it to your .env file."
    )

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


def ask_agent(question):

    print("\nConnecting to Gemini...")

    chat = client.chats.create(
        model=MODEL,
        config={
            "tools": [get_product_price]
        }
    )

    print("Waiting for AI response...")

    response = chat.send_message(question)

    return response.text



if __name__ == "__main__":

    print("===================================")
    print("     AI TOOL-CALLING SHOPPING AGENT")
    print("===================================")

    print("Ask about a product price.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            answer = ask_agent(question)
            print("\nAgent:", answer)

        except Exception as error:
            print("\nError:", error)
