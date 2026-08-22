import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

print("=" * 50)
print("GROQ TEST")
print("=" * 50)

if not api_key:
    print("ERROR: GROQ_API_KEY is missing")
    exit()

print("API KEY FOUND: YES")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"

print("MODEL:", MODEL)

try:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": "Reply with exactly: GROQ WORKING"
            }
        ],
        temperature=0
    )

    print("\nSUCCESS!")
    print(response.choices[0].message.content)

except Exception as e:
    print("\nERROR:")
    print(type(e).__name__)
    print(e)