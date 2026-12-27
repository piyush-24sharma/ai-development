from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

client = OpenAI(base_url=os.getenv("BASE_URL"),
 api_key=os.getenv("API_KEY"))


response = client.responses.create(
    model = os.getenv("MODEL"),
    input = [
        {
            "role": "user",
            "content": "I have 10 years of experience in Drupal development. I want to transition into AI development. What steps should I take to make this transition successfully?"
        }
    ]
)

print(response.output_text)