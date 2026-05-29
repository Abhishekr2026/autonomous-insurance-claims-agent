from extractor import extract_fields

with open("claim1.txt", "r") as f:
    text = f.read()

data = extract_fields(text)

mandatory_fields = [
    "policy_number",
    "policyholder_name",
    "date",
    "location",
    "claim_type",
    "estimated_damage",
    "description"
]

missing = []

for field in mandatory_fields:
    if field not in data:
        missing.append(field)

print("Missing Fields:")
print(missing)