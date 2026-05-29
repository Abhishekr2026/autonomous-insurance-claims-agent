import ollama
import json

with open("claim1.txt", "r") as f:
    text = f.read()

prompt = f"""
Extract the following insurance claim fields and return ONLY valid JSON.

Fields:
- Policy Number
- Policyholder Name
- Effective Dates
- Date
- Time
- Location
- Description
- Claimant
- Contact Details
- Asset Type
- Asset ID
- Estimated Damage
- Claim Type
- Attachments
- Initial Estimate

Document:
{text}
"""

response = ollama.chat(
    model="phi3:mini",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response["message"]["content"])