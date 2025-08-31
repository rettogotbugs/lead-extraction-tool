# 📦 Installation Guide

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
   venv\Scripts\activate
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
