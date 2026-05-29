import re

def extract_fields(text):

    fields = {}

    
    patterns = {
    "policy_number": r"Policy Number:\s*(.*)",
    "policyholder_name": r"Policyholder Name:\s*(.*)",
    "effective_dates": r"Effective Dates:\s*(.*)",
    "date": r"Date:\s*(.*)",
    "time": r"Time:\s*(.*)",
    "location": r"Location:\s*(.*)",
    "description": r"Description:\s*(.*)",
    "claimant": r"Claimant:\s*(.*)",
    "contact_details": r"Contact Details:\s*(.*)",
    "asset_type": r"Asset Type:\s*(.*)",
    "asset_id": r"Asset ID:\s*(.*)",
    "estimated_damage": r"Estimated Damage:\s*(.*)",
    "claim_type": r"Claim Type:\s*(.*)",
    "attachments": r"Attachments:\s*(.*)",
    "initial_estimate": r"Initial Estimate:\s*(.*)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text)

        if match:
            fields[key] = match.group(1).strip()

    return fields


with open("claim1.txt", "r") as f:
    text = f.read()

data = extract_fields(text)

print("Extracted Fields:")
print(data)