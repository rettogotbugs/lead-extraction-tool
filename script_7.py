# Create the comprehensive README.md
readme_content = '''# 🔍 Lead Extraction Tool

A powerful Python application for extracting structured data from unstructured text. Built with Streamlit, this tool automatically identifies and extracts emails, phone numbers, names, addresses, websites, and business information from raw text data.

## ✨ Features

### 🎯 Data Extraction
- **📧 Email Addresses**: Extract and validate email addresses with domain analysis
- **📱 Phone Numbers**: Extract phone numbers with international format support and carrier detection
- **🌐 Websites**: Extract URLs and analyze domain information
- **👤 Names**: Identify person names using pattern recognition
- **🏠 Addresses**: Extract physical addresses with street information
- **🏢 Business Names**: Identify business and company names

### 🛠 Advanced Functionality
- **✅ Data Validation**: Verify extracted emails and phone numbers
- **🔄 Deduplication**: Remove duplicate entries automatically
- **📊 Export Options**: CSV, Excel, and JSON export formats
- **📋 Batch Processing**: Process multiple files or large text blocks
- **🌍 International Support**: Handle international phone numbers and formats

### 💻 User Interface
- **🎨 Modern Web Interface**: Clean, responsive Streamlit-based UI
- **📝 Multiple Input Methods**: Text input, file upload, or sample data
- **📊 Real-time Preview**: Live statistics and quick preview
- **🔍 Advanced Filtering**: Filter results by validity and type
- **📈 Summary Reports**: Detailed extraction statistics

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project**:
   ```bash
   # If you have git
   git clone <your-repo-url>
   cd lead_extraction_tool
   
   # Or download and extract the ZIP file
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # Activate on Windows
   venv\\Scripts\\activate
   
   # Activate on macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Download spaCy language model** (for enhanced name extraction):
   ```bash
   python -m spacy download en_core_web_sm
   ```

### Running the Application

1. **Start the Streamlit app**:
   ```bash
   streamlit run main.py
   ```

2. **Open your browser** and navigate to `http://localhost:8501`

3. **Start extracting data**:
   - Paste text, upload a file, or use sample data
   - Select the fields you want to extract
   - Click "Extract Data" and view results
   - Export your data in your preferred format

## 📖 Usage Examples

### Basic Text Extraction
```python
from extraction_engine import LeadExtractor

# Initialize the extractor
extractor = LeadExtractor()

# Sample text
text = """
Contact John Smith at john.smith@example.com or call +1-555-123-4567.
Visit our website at https://example.com for more information.
"""

# Extract all data
results = extractor.extract_all(text)

# Convert to DataFrame for easy viewing
df = extractor.to_dataframe(results)
print(df)
```

### Selective Field Extraction
```python
# Extract only emails and phones
fields = ['emails', 'phones']
results = extractor.extract_all(text, fields)

# Access specific results
emails = results['emails']
phones = results['phones']

for email in emails:
    print(f"Email: {email['email']}, Valid: {email['valid']}")
```

### Batch Processing
```python
# Process multiple text blocks
texts = [
    "Contact info for Business A...",
    "Details for Business B...",
    "Information about Business C..."
]

all_results = []
for text in texts:
    results = extractor.extract_all(text)
    all_results.append(results)
```

## 🏗 Project Structure

```
lead_extraction_tool/
├── main.py                 # Streamlit web application
├── extraction_engine.py    # Core extraction logic
├── utils.py                # Utility functions
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── sample_data.txt        # Sample data for testing
└── tests/
    └── test_extraction.py  # Unit tests
```

## 🔧 Configuration

### Extraction Fields
You can customize which fields to extract by modifying the `fields` parameter:

```python
# Available fields
fields = [
    'emails',           # Email addresses
    'phones',           # Phone numbers  
    'websites',         # Website URLs
    'names',            # Person names
    'addresses',        # Physical addresses
    'business_names'    # Business/company names
]
```

### Regex Patterns
The extraction patterns can be customized in `extraction_engine.py`:

```python
self.patterns = {
    'email': r'\\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Z|a-z]{2,}\\b',
    'phone': r'(?:\\+?\\d{1,3}[\\s\\-\\(\\)]?)?(?:\\(?\\d{2,4}\\)?[\\s\\-]?)?\\d{3,4}[\\s\\-]?\\d{4}',
    # ... other patterns
}
```

## 📊 Export Formats

### CSV Export
- Standard comma-separated values
- Headers included
- Compatible with Excel and Google Sheets

### Excel Export
- Formatted spreadsheet with headers
- Auto-adjusted column widths
- Professional styling

### JSON Export
- Structured data format
- Preserves all metadata
- API-friendly format

## 🧪 Testing

Run the unit tests to verify functionality:

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python tests/test_extraction.py

# Run with verbose output
python -m pytest tests/ -v
```

## 🎯 Use Cases

### 📈 Sales & Marketing
- Extract leads from business directories
- Process contact lists from events
- Analyze competitor contact information
- Build prospect databases

### 🏢 Business Operations
- Process customer inquiries
- Extract contact info from documents
- Organize vendor information
- Create contact databases

### 🔍 Data Analysis
- Clean and structure unorganized data
- Prepare data for CRM systems
- Validate contact information
- Generate data quality reports

## 🔧 Advanced Features

### Email Validation
- Syntax validation using email-validator
- Domain verification
- Personal vs business email classification
- Disposable email detection

### Phone Number Processing
- International format support using phonenumbers library
- Carrier identification
- Geographic location detection
- Mobile vs landline classification

### Data Deduplication
- Smart duplicate detection
- Configurable deduplication rules
- Preserve data integrity
- Maintain extraction metadata

## 🚨 Troubleshooting

### Common Issues

1. **Import Errors**:
   ```bash
   # Ensure all dependencies are installed
   pip install -r requirements.txt
   
   # For spaCy model issues
   python -m spacy download en_core_web_sm
   ```

2. **Performance Issues**:
   - Use smaller text chunks for large documents
   - Consider selective field extraction
   - Enable deduplication to reduce output size

3. **Validation Errors**:
   - Check internet connection for email validation
   - Verify phone number formats are recognizable
   - Review regex patterns for edge cases

### Error Messages

- **"No module named 'extraction_engine'"**: Ensure you're running from the correct directory
- **"spaCy model not found"**: Install the English model with `python -m spacy download en_core_web_sm`
- **"Validation failed"**: Check that extracted data meets validation criteria

## 🤝 Contributing

Contributions are welcome! Here's how to contribute:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Make your changes** and add tests
4. **Run the test suite**: `python -m pytest`
5. **Submit a pull request**

### Development Setup
```bash
# Clone your fork
git clone <your-fork-url>
cd lead_extraction_tool

# Install development dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black flake8

# Run tests
python -m pytest tests/ -v

# Format code
black *.py

# Check code style
flake8 *.py
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Streamlit** - For the amazing web app framework
- **phonenumbers** - For phone number validation and formatting
- **spaCy** - For natural language processing capabilities
- **pandas** - For data manipulation and export functionality

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review existing issues in the GitHub repository
3. Create a new issue with detailed information
4. Include sample data and error messages when reporting bugs

## 🔮 Future Enhancements

- [ ] **AI-powered extraction** using NLP models
- [ ] **Address parsing** with geographic validation
- [ ] **Social media profile detection**
- [ ] **API endpoint** for programmatic access
- [ ] **Bulk file processing** with progress tracking
- [ ] **Custom regex pattern editor**
- [ ] **Data export to CRM systems**
- [ ] **Multi-language support**

---

**Happy Extracting! 🎉**

Made with ❤️ using Python and Streamlit
'''

with open('lead_extraction_tool/README.md', 'w') as f:
    f.write(readme_content)

print("README.md created successfully!")
print(f"File size: {len(readme_content)} characters")