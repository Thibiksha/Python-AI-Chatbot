
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API Key not found. Check your .env file.")
    exit()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Heading
print("=" * 45)
print("       PYTHON AI CHATBOT")
print("=" * 45)

# Get user name
name = input("\nEnter your name: ")

print(f"\nWelcome {name}!")
print("Ask me anything. Type 'exit' to quit.")

# Chatbot loop
while True:

    question = input(f"\n{name}: ")

    if question.lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=question
        )

        print("\nAI:")
        print(response.text)

    except Exception as e:
        print("\nAI: Sorry, something went wrong.")
        print("Error:", e)

# Close connection
client.close()
