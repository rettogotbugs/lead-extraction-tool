# Let's create the complete Python project structure for the lead extraction tool
import os

# Create the project directory structure
project_structure = {
    'lead_extraction_tool': {
        'main.py': '',
        'extraction_engine.py': '',
        'utils.py': '',
        'requirements.txt': '',
        'README.md': '',
        'sample_data.txt': '',
        'tests/': {
            'test_extraction.py': ''
        }
    }
}

def create_directory(path):
    """Create directory if it doesn't exist"""
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"Created directory: {path}")

# Create project root directory
create_directory('lead_extraction_tool')
create_directory('lead_extraction_tool/tests')

print("Project structure created successfully!")
print("\nProject tree:")
print("lead_extraction_tool/")
print("├── main.py")
print("├── extraction_engine.py") 
print("├── utils.py")
print("├── requirements.txt")
print("├── README.md")
print("├── sample_data.txt")
print("└── tests/")
print("    └── test_extraction.py")