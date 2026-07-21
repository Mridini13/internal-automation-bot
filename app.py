import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Read the input file
with open("sample_input.txt", "r", encoding="utf-8") as file:
    issue = file.read()

prompt = f"""
You are an Internal Automation Bot.

Read the issue below and generate:

1. Issue Summary
2. Possible Root Cause
3. Recommended Action Items
4. Priority (High/Medium/Low)

Issue:
{issue}
"""

try:
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt
    )

    print("\n===== INTERNAL AUTOMATION BOT =====\n")
    print(response.text)

except Exception as e:
    print("Error:", e)