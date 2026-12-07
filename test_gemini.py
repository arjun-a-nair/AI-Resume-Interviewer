
from google import genai
import os

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain Python lists in two simple sentences."
)

print("\nGemini Response:\n")
print(response.text)
