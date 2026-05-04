import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Step 1: Generate Business Plan (JSON)
def generate_business_plan(user_input):
    prompt = f"""
You are an expert AI business consultant.

Return ONLY valid JSON. No extra text.

Format:
{{
  "business_name": "",
  "target_market": "",
  "investment_required": "",
  "steps": [],
  "risks": [],
  "profit_potential": ""
}}

User Input:
{user_input}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# Step 2: Safe Generate (Retry + Validation)
def safe_generate_plan(user_input):
    for i in range(3):
        try:
            output = generate_business_plan(user_input)
            return json.loads(output)
        except:
            print("Retrying...")

    return {"error": "Failed to generate valid JSON"}


# Step 3: Generate Email
def generate_email(plan):
    prompt = f"""
You are a business expert.

Write a professional email based on this plan:

{plan}

Make it:
- Clear
- Persuasive
- Ready to send
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# Step 4: Main Flow
user_input = input("Enter business idea: ")

plan = safe_generate_plan(user_input)

print("\n=== BUSINESS PLAN (JSON) ===\n")
print(json.dumps(plan, indent=2))

email = generate_email(plan)

print("\n=== EMAIL ===\n")
print(email)