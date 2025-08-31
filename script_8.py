# Create additional setup files

# Create setup.py for packaging
setup_py_content = '''"""
Setup script for Lead Extraction Tool
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="lead-extraction-tool",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A powerful tool for extracting structured data from unstructured text",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/lead-extraction-tool",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Text Processing",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "lead-extractor=main:main",
        ],
    },
    include_package_data=True,
    keywords="lead extraction, data mining, text processing, contact extraction, email extraction, phone extraction",
)
'''

with open('lead_extraction_tool/setup.py', 'w') as f:
    f.write(setup_py_content)

# Create .gitignore
gitignore_content = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Virtual Environment
venv/
env/
ENV/
env.bak/
venv.bak/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Streamlit
.streamlit/

# Logs
*.log
logs/

# Test coverage
.coverage
htmlcov/
.pytest_cache/

# Jupyter Notebook
.ipynb_checkpoints

# pyenv
.python-version

# Environment variables
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# Temporary files
*.tmp
*.temp
temp/
tmp/
'''

with open('lead_extraction_tool/.gitignore', 'w') as f:
    f.write(gitignore_content)

# Create LICENSE file
license_content = '''MIT License

Copyright (c) 2025 Lead Extraction Tool

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''

with open('lead_extraction_tool/LICENSE', 'w') as f:
    f.write(license_content)

# Create run.py for easy execution
run_py_content = '''#!/usr/bin/env python3
"""
Lead Extraction Tool - Easy Launcher
Run this file to start the Streamlit application
"""

import subprocess
import sys
import os

def main():
    """Main function to run the Streamlit app"""
    try:
        # Change to the directory containing this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)
        
        print("🔍 Starting Lead Extraction Tool...")
        print("📝 The application will open in your default web browser")
        print("🌐 Access URL: http://localhost:8501")
        print("⏹️  Press Ctrl+C to stop the application")
        print("-" * 50)
        
        # Run Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "main.py"])
        
    except KeyboardInterrupt:
        print("\\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")
        print("\\n💡 Make sure you have installed all dependencies:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main()
'''

with open('lead_extraction_tool/run.py', 'w') as f:
    f.write(run_py_content)

# Create batch file for Windows users
batch_content = '''@echo off
echo Starting Lead Extraction Tool...
python run.py
pause
'''

with open('lead_extraction_tool/run.bat', 'w') as f:
    f.write(batch_content)

# Create shell script for Unix users
shell_content = '''#!/bin/bash
echo "Starting Lead Extraction Tool..."
python3 run.py
'''

with open('lead_extraction_tool/run.sh', 'w') as f:
    f.write(shell_content)

print("Additional setup files created successfully!")
print("✅ setup.py")
print("✅ .gitignore") 
print("✅ LICENSE")
print("✅ run.py")
print("✅ run.bat (Windows)")
print("✅ run.sh (Unix/Linux/macOS)")