from extractor import extract_fields

# Read claim file
with open("claim1.txt", "r") as file:
    text = file.read()

# Extract data
data = extract_fields(text)

print("Extracted Fields:")
print(data)

# Required fields from assignment
required_fields = [
    "policy_number",
    "policyholder_name",
    "date",
    "location",
    "claim_type",
    "estimated_damage"
]

# Find missing fields
missing_fields = []

for field in required_fields:
    if field not in data or not data[field]:
        missing_fields.append(field)

# Get values safely
description = data.get("description", "").lower()
claim_type = data.get("claim_type", "").lower()

try:
    damage = int(data.get("estimated_damage", 0))
except ValueError:
    damage = 0

# Routing Rules
if missing_fields:
    route = "Manual Review"
    reason = "Missing mandatory fields"

elif any(word in description for word in ["fraud", "inconsistent", "staged"]):
    route = "Investigation Flag"
    reason = "Suspicious keywords found"

elif claim_type == "injury":
    route = "Specialist Queue"
    reason = "Injury claim"

elif damage < 25000:
    route = "Fast-track"
    reason = "Damage below 25000"

else:
    route = "Manual Review"
    reason = "High damage amount"

# Output
print("\nMissing Fields:", missing_fields)
print("Recommended Route:", route)
print("Reason:", reason)