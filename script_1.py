# Create the requirements.txt file
requirements_content = """streamlit>=1.28.0
pandas>=1.5.0
phonenumbers>=8.13.0
spacy>=3.7.0
tldextract>=3.4.0
openpyxl>=3.1.0
xlsxwriter>=3.1.0
email-validator>=2.1.0
regex>=2023.0.0
"""

with open('lead_extraction_tool/requirements.txt', 'w') as f:
    f.write(requirements_content)

print("requirements.txt created successfully!")
print("\nContent:")
print(requirements_content)