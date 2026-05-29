\# Autonomous Insurance Claims Processing Agent



\## Overview

This project processes FNOL (First Notice of Loss) insurance claim documents.



Features:

\- Extracts key claim fields

\- Validates mandatory fields

\- Routes claims to the appropriate workflow

\- Generates structured JSON output



\## Project Structure



extractor.py

validator.py

router.py

output.py

claim1.txt

requirements.txt



\## Installation



Create virtual environment:



python -m venv venv



Activate:



venv\\Scripts\\activate



Install dependencies:



pip install pymupdf



\## Run



Field Extraction:



python extractor.py



Validation:



python validator.py



Routing:



python router.py



Final Output:



python output.py



\## Routing Rules



\- Damage < 25000 → Fast-track

\- Missing fields → Manual Review

\- Fraud keywords → Investigation Flag

\- Injury claims → Specialist Queue



\## Sample Output



{

&#x20;   "extractedFields": {},

&#x20;   "missingFields": \[],

&#x20;   "recommendedRoute": "Fast-track",

&#x20;   "reasoning": "Damage below 25000"

}

