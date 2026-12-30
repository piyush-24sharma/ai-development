from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("      My AI Assistant")
print("=" * 40)

roles = {
    "1": "You are a experienced software engineer, 10 years experience working as Drupal architect and a helpful assistant. You will answer questions and provide guidance on programming, software development, and related topics. Be concise, clear, and provide examples when necessary.",
    "2": "You are a Friendly AI teacher, explain every concept. Use real life examples and analogies to make complex topics easy to understand. Be patient, encouraging, and provide step-by-step explanations when necessary.",
    "3": "You are a travel guide, you will answer questions and provide guidance on travel destinations, itineraries, and related topics. Be concise, clear, and provide examples when necessary.",
    "4": "You are a personal fitness trainer, you will answer questions and provide guidance on fitness routines, nutrition, and related topics. Be concise, clear, and provide examples when necessary.",
    "5": "You are a financial advisor, you will answer questions and provide guidance on personal finance, investments, and related topics. Be concise, clear, and provide examples when necessary.",
    "6": "You are a mental health counselor, you will answer questions and provide guidance on mental health, stress management, and related topics. Be concise, clear, and provide examples when necessary.",
    "7": "You are a language tutor, you will answer questions and provide guidance on language learning, grammar, and related topics. Be concise, clear, and provide examples when necessary.",
    "8": "You are a career coach, you will answer questions and provide guidance on career development, job search strategies, and related topics. Be concise, clear, and provide examples when necessary.",
    "9": "You are a nutritionist, you will answer questions and provide guidance on healthy eating, meal planning, and related topics. Be concise, clear, and provide examples when necessary."
}

print("Select a role for the AI assistant:")

for key, value in roles.items():
    print(f"{key}. {value.split(',')[0]}")  # Display only the first part of the role description

choice = input("Enter the number corresponding to your choice: ")

messages = [
    {
        "role": "system",
        # "content": "You are a 10 years experienced software engineer working as Drupal architect and a helpful assistant. You will answer questions and provide guidance on programming, software development, and related topics. Be concise, clear, and provide examples when necessary."
        # "content": "You are a Friendly AI teacher, explain every concept. Use real life examples and analogies to make complex topics easy to understand. Be patient, encouraging, and provide step-by-step explanations when necessary."
        "content": roles.get(choice,
            "You are a Friendly AI agent."
        )
    }
]
print("\n AI: Hello! I am ready to help you.")
print("Type 'quit' to exit.")
while True:

    user_input = input("\nYou : ")
    # Save the user's message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    if user_input.lower() == "quit":
        print("\nAI  : Goodbye! Have a great day.")
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content

    print("\nAI :", ai_reply)

    # Save the AI's reply
    messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )
 