# Create a demo script to show the functionality
demo_py_content = '''#!/usr/bin/env python3
"""
Lead Extraction Tool - Demo Script
Demonstrates the core functionality without the web interface
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from extraction_engine import LeadExtractor
from utils import deduplicate_data, create_summary_report

def main():
    """Run a demo of the lead extraction functionality"""
    
    print("🔍 Lead Extraction Tool - Demo")
    print("=" * 50)
    
    # Initialize the extractor
    extractor = LeadExtractor()
    
    # Sample data
    sample_text = """
    Pizza Planet Restaurant, 123 Main Street, New York, NY 10001, +1-212-555-1234, contact@pizzaplanet.com, www.pizzaplanet.com

    Joe's Plumbing Services LLC, 456 Elm Street, Chicago, IL 60601, +1-773-222-9876, info@joesplumbing.com

    Sarah Johnson, Marketing Manager at TechCorp Inc, sarah.johnson@techcorp.com, (555) 123-4567, 789 Oak Avenue, San Francisco, CA

    Mike Wilson Real Estate, 321 Pine Road, Boston, MA, mike@wilsonrealty.com, +1 617-555-0123, https://wilsonrealty.com

    ACME Consulting Group, John Smith - CEO, 654 Maple Drive, Los Angeles, CA 90210, john.smith@acmeconsulting.biz, Tel: 323.555.7890
    """
    
    print("📝 Sample Text:")
    print("-" * 30)
    print(sample_text.strip())
    print("\\n")
    
    # Extract data
    print("🚀 Extracting data...")
    results = extractor.extract_all(sample_text)
    
    # Remove duplicates
    print("🔄 Removing duplicates...")
    results = deduplicate_data(results)
    
    # Display results
    print("\\n📊 EXTRACTION RESULTS")
    print("=" * 50)
    
    # Emails
    if results.get('emails'):
        print("\\n📧 EMAIL ADDRESSES:")
        print("-" * 20)
        for i, email in enumerate(results['emails'], 1):
            status = "✅ Valid" if email['valid'] else "❌ Invalid"
            print(f"{i}. {email['email']} ({status}, {email['type']}, {email['domain']})")
    
    # Phones
    if results.get('phones'):
        print("\\n📱 PHONE NUMBERS:")
        print("-" * 18)
        for i, phone in enumerate(results['phones'], 1):
            status = "✅ Valid" if phone['valid'] else "❌ Invalid"
            formatted = phone.get('formatted', phone['raw'])
            country = phone.get('country', 'Unknown')
            print(f"{i}. {formatted} ({status}, {country})")
    
    # Websites
    if results.get('websites'):
        print("\\n🌐 WEBSITES:")
        print("-" * 12)
        for i, website in enumerate(results['websites'], 1):
            print(f"{i}. {website['url']} (Domain: {website['domain']})")
    
    # Names
    if results.get('names'):
        print("\\n👤 NAMES:")
        print("-" * 8)
        for i, name in enumerate(results['names'], 1):
            print(f"{i}. {name}")
    
    # Addresses
    if results.get('addresses'):
        print("\\n🏠 ADDRESSES:")
        print("-" * 12)
        for i, address in enumerate(results['addresses'], 1):
            print(f"{i}. {address}")
    
    # Business names
    if results.get('business_names'):
        print("\\n🏢 BUSINESS NAMES:")
        print("-" * 17)
        for i, business in enumerate(results['business_names'], 1):
            print(f"{i}. {business}")
    
    # Create summary report
    print("\\n")
    print("📈 SUMMARY REPORT")
    print("=" * 50)
    summary = create_summary_report(results)
    print(summary)
    
    # Convert to DataFrame and show
    print("📊 DATA TABLE")
    print("=" * 50)
    df = extractor.to_dataframe(results)
    print(df.to_string(index=False))
    
    print("\\n✅ Demo completed!")
    print("\\n💡 To run the full web application:")
    print("   python run.py")
    print("   or")
    print("   streamlit run main.py")

if __name__ == "__main__":
    try:
        main()
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("\\n💡 Make sure you have installed all dependencies:")
        print("   pip install -r requirements.txt")
        print("\\n📦 You may also need to install the spaCy model:")
        print("   python -m spacy download en_core_web_sm")
    except Exception as e:
        print(f"❌ Error: {e}")
'''

with open('lead_extraction_tool/demo.py', 'w') as f:
    f.write(demo_py_content)

# Create INSTALL.md with detailed installation instructions
install_md_content = '''# 📦 Installation Guide

This guide will walk you through setting up the Lead Extraction Tool on your system.

## 🔧 Prerequisites

Before installing the Lead Extraction Tool, make sure you have:

- **Python 3.8 or higher** installed on your system
- **pip** (Python package installer)
- **Internet connection** for downloading dependencies

### Check Python Version

```bash
python --version
# or
python3 --version
```

If you don't have Python installed, download it from [python.org](https://www.python.org/downloads/).

## 🚀 Quick Installation

### Option 1: Automatic Setup (Recommended)

1. **Download the project** and extract it to your desired folder

2. **Run the setup script**:
   
   **Windows:**
   ```bash
   run.bat
   ```
   
   **macOS/Linux:**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

3. **The application will automatically**:
   - Create a virtual environment
   - Install all dependencies
   - Launch the web interface

### Option 2: Manual Installation

1. **Navigate to the project folder**:
   ```bash
   cd lead_extraction_tool
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   
   **Windows:**
   ```bash
   venv\\Scripts\\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install the required packages**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Download spaCy language model**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

6. **Run the application**:
   ```bash
   streamlit run main.py
   ```

## 🔍 Verification

To verify the installation worked correctly:

1. **Run the demo script**:
   ```bash
   python demo.py
   ```

2. **Run the test suite**:
   ```bash
   python -m pytest tests/ -v
   ```

3. **Start the web application**:
   ```bash
   streamlit run main.py
   ```

## 🐛 Troubleshooting

### Common Issues

#### 1. Python Not Found
**Error**: `'python' is not recognized as an internal or external command`

**Solution**: 
- Install Python from [python.org](https://www.python.org/downloads/)
- Make sure to check "Add Python to PATH" during installation
- Restart your terminal/command prompt

#### 2. Permission Errors
**Error**: `Permission denied` or `Access denied`

**Solution**:
- Run as administrator (Windows) or use `sudo` (macOS/Linux)
- Or install in a user directory using `pip install --user`

#### 3. Module Import Errors
**Error**: `ModuleNotFoundError: No module named 'streamlit'`

**Solution**:
```bash
# Make sure virtual environment is activated
# Then reinstall requirements
pip install -r requirements.txt
```

#### 4. spaCy Model Issues
**Error**: `OSError: [E050] Can't find model 'en_core_web_sm'`

**Solution**:
```bash
python -m spacy download en_core_web_sm
```

#### 5. Port Already in Use
**Error**: `Port 8501 is already in use`

**Solution**:
```bash
# Use a different port
streamlit run main.py --server.port 8502
```

## 🖥 System-Specific Instructions

### Windows

If you encounter issues with Windows:

1. **Use Command Prompt or PowerShell as Administrator**
2. **Install Microsoft Visual C++ Redistributable** if you get compilation errors
3. **Consider using Windows Subsystem for Linux (WSL)** for better compatibility

### macOS

For macOS users:

1. **Install Xcode Command Line Tools**:
   ```bash
   xcode-select --install
   ```

2. **Use Homebrew** to install Python if needed:
   ```bash
   brew install python
   ```

### Linux

For Linux users:

1. **Install Python development headers**:
   ```bash
   # Ubuntu/Debian
   sudo apt-get install python3-dev python3-pip
   
   # CentOS/RHEL/Fedora
   sudo yum install python3-devel python3-pip
   ```

## 🌐 Deployment Options

### Local Development
The default setup runs the application locally on `http://localhost:8501`

### Cloud Deployment

#### Streamlit Cloud
1. Push your code to GitHub
2. Connect your GitHub repo to [Streamlit Cloud](https://streamlit.io/cloud)
3. Deploy with one click

#### Heroku
1. Create a `Procfile`:
   ```
   web: streamlit run main.py --server.port=$PORT --server.address=0.0.0.0
   ```
2. Deploy to Heroku

#### Docker
Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
RUN python -m spacy download en_core_web_sm

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "main.py"]
```

## 📊 Performance Optimization

For better performance with large datasets:

1. **Increase memory allocation**:
   ```bash
   streamlit run main.py --server.maxUploadSize=200
   ```

2. **Use virtual environment** to avoid conflicts

3. **Close other applications** when processing large files

## 🔐 Security Considerations

When deploying to production:

1. **Use HTTPS** for web deployment
2. **Implement user authentication** if needed
3. **Validate all inputs** before processing
4. **Set up proper logging** for monitoring

## 📞 Getting Help

If you still encounter issues:

1. **Check the FAQ** in the README.md
2. **Run the demo script** to isolate issues
3. **Check the logs** for detailed error messages
4. **Create an issue** on GitHub with:
   - Your operating system
   - Python version
   - Complete error message
   - Steps to reproduce

## 🎯 Next Steps

Once installed successfully:

1. **Try the demo**: `python demo.py`
2. **Read the usage guide** in README.md
3. **Explore the web interface**: `streamlit run main.py`
4. **Run the tests** to understand the codebase
5. **Customize the patterns** for your specific needs

Happy extracting! 🚀
'''

with open('lead_extraction_tool/INSTALL.md', 'w') as f:
    f.write(install_md_content)

print("Created additional project files:")
print("✅ demo.py - Demonstration script")
print("✅ INSTALL.md - Detailed installation guide")

# Display final project structure
print("\\n🏗️ COMPLETE PROJECT STRUCTURE:")
print("lead_extraction_tool/")
print("├── main.py                 # Streamlit web application")
print("├── extraction_engine.py    # Core extraction logic")
print("├── utils.py                # Utility functions")
print("├── demo.py                 # Demo script")
print("├── run.py                  # Application launcher")
print("├── run.bat                 # Windows batch file")
print("├── run.sh                  # Unix shell script")
print("├── setup.py                # Package setup script")
print("├── requirements.txt        # Python dependencies")
print("├── README.md              # Main documentation")
print("├── INSTALL.md             # Installation guide")
print("├── LICENSE                # MIT license")
print("├── .gitignore             # Git ignore file")
print("├── sample_data.txt        # Sample data for testing")
print("└── tests/")
print("    └── test_extraction.py  # Unit tests")

print("\\n🎉 PROJECT COMPLETE!")
print("\\n📁 Total files created: 16")
print("\\n🚀 To get started:")
print("1. cd lead_extraction_tool")
print("2. pip install -r requirements.txt")
print("3. python -m spacy download en_core_web_sm")
print("4. python run.py")
print("\\n✨ The web application will open at http://localhost:8501")