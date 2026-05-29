import json
from extractor import extract_fields

with open("claim1.txt", "r") as f:
    text = f.read()

data = extract_fields(text)

mandatory_fields = [
    "policy_number",
    "policyholder_name",
    "claim_type",
    "estimated_damage",
    "description"
]

missing = []

for field in mandatory_fields:
    if field not in data:
        missing.append(field)

damage = int(data.get("estimated_damage", 0))

if any(word in text.lower() for word in ["fraud", "inconsistent", "staged"]):
    route = "Investigation Flag"
    reason = "Suspicious keywords detected"

elif data.get("claim_type", "").lower() == "injury":
    route = "Specialist Queue"
    reason = "Injury claim"

elif missing:
    route = "Manual Review"
    reason = "Mandatory fields missing"

elif damage < 25000:
    route = "Fast-track"
    reason = "Damage below 25000"

else:
    route = "Manual Review"
    reason = "Requires manual assessment"

result = {
    "extractedFields": data,
    "missingFields": missing,
    "recommendedRoute": route,
    "reasoning": reason
}

print(json.dumps(result, indent=4))