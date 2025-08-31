# Create the main.py - Streamlit application
main_py_content = '''"""
Lead Extraction Tool - Streamlit Web Application
A tool for extracting structured data from unstructured text.
"""

import streamlit as st
import pandas as pd
import io
from extraction_engine import LeadExtractor
from utils import export_to_csv, export_to_excel, deduplicate_data, get_sample_data
import time

# Configure Streamlit page
st.set_page_config(
    page_title="Lead Extraction Tool",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 3rem;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🔍 Lead Extraction Tool</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Extract emails, phone numbers, names, addresses, and more from unstructured text</p>', unsafe_allow_html=True)
    
    # Initialize the extractor
    if 'extractor' not in st.session_state:
        st.session_state.extractor = LeadExtractor()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Field selection
        st.subheader("Select Fields to Extract:")
        extract_emails = st.checkbox("📧 Email Addresses", value=True)
        extract_phones = st.checkbox("📱 Phone Numbers", value=True)
        extract_websites = st.checkbox("🌐 Websites", value=True)
        extract_names = st.checkbox("👤 Names", value=True)
        extract_addresses = st.checkbox("🏠 Addresses", value=False)
        extract_business_names = st.checkbox("🏢 Business Names", value=False)
        
        # Additional options
        st.subheader("Options:")
        remove_duplicates = st.checkbox("🔄 Remove Duplicates", value=True)
        show_validation = st.checkbox("✅ Show Validation Status", value=True)
        
        # Sample data button
        if st.button("📋 Load Sample Data"):
            st.session_state.sample_loaded = True
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Input Text")
        
        # Text input methods
        input_method = st.radio(
            "Choose input method:",
            ["Paste Text", "Upload File", "Use Sample Data"],
            horizontal=True
        )
        
        text_input = ""
        
        if input_method == "Paste Text":
            text_input = st.text_area(
                "Paste your unstructured text here:",
                height=300,
                placeholder="Example:\\nPizza Planet, 123 Main St, New York, +1-212-555-1234, pizzaplanet@gmail.com\\nJoe's Plumbing, 456 Elm St, Chicago, +1-773-222-9876, joesplumbing@yahoo.com"
            )
            
        elif input_method == "Upload File":
            uploaded_file = st.file_uploader(
                "Choose a text file",
                type=['txt', 'csv'],
                help="Upload a .txt or .csv file containing the text to extract from"
            )
            
            if uploaded_file is not None:
                try:
                    # Read file content
                    if uploaded_file.type == "text/plain":
                        text_input = str(uploaded_file.read(), "utf-8")
                    elif uploaded_file.type == "text/csv":
                        # Read CSV and convert to text
                        df = pd.read_csv(uploaded_file)
                        text_input = df.to_string()
                    
                    st.success(f"File '{uploaded_file.name}' loaded successfully!")
                    st.text_area("File content preview:", text_input[:500] + "..." if len(text_input) > 500 else text_input, height=150)
                    
                except Exception as e:
                    st.error(f"Error reading file: {e}")
                    
        elif input_method == "Use Sample Data":
            if st.session_state.get('sample_loaded', False) or st.button("Load Sample Data"):
                text_input = get_sample_data()
                st.text_area("Sample data loaded:", text_input, height=200)
    
    with col2:
        st.subheader("📊 Quick Stats")
        
        if text_input:
            # Show quick stats about the input
            word_count = len(text_input.split())
            char_count = len(text_input)
            line_count = len(text_input.split('\\n'))
            
            st.metric("Words", word_count)
            st.metric("Characters", char_count)
            st.metric("Lines", line_count)
            
            # Show extraction preview
            st.subheader("🔍 Quick Preview")
            preview_text = text_input[:200] + "..." if len(text_input) > 200 else text_input
            st.text(preview_text)
    
    # Process button and results
    if st.button("🚀 Extract Data", type="primary", use_container_width=True):
        if not text_input.strip():
            st.error("Please provide some text to extract from!")
            return
        
        # Build fields list
        fields = []
        if extract_emails:
            fields.append('emails')
        if extract_phones:
            fields.append('phones')
        if extract_websites:
            fields.append('websites')
        if extract_names:
            fields.append('names')
        if extract_addresses:
            fields.append('addresses')
        if extract_business_names:
            fields.append('business_names')
        
        if not fields:
            st.error("Please select at least one field to extract!")
            return
        
        # Show progress
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Extract data
            status_text.text("🔍 Analyzing text...")
            progress_bar.progress(20)
            
            extracted_data = st.session_state.extractor.extract_all(text_input, fields)
            progress_bar.progress(60)
            
            # Remove duplicates if requested
            if remove_duplicates:
                status_text.text("🔄 Removing duplicates...")
                extracted_data = deduplicate_data(extracted_data)
                progress_bar.progress(80)
            
            # Convert to DataFrame
            status_text.text("📊 Organizing results...")
            df = st.session_state.extractor.to_dataframe(extracted_data)
            progress_bar.progress(100)
            
            status_text.text("✅ Extraction completed!")
            time.sleep(1)
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            # Store results in session state
            st.session_state.results = {
                'extracted_data': extracted_data,
                'dataframe': df
            }
            
        except Exception as e:
            st.error(f"Error during extraction: {e}")
            return
    
    # Display results
    if 'results' in st.session_state and not st.session_state.results['dataframe'].empty:
        st.header("📋 Extraction Results")
        
        df = st.session_state.results['dataframe']
        extracted_data = st.session_state.results['extracted_data']
        
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            email_count = len(extracted_data.get('emails', []))
            st.metric("📧 Emails", email_count)
            
        with col2:
            phone_count = len(extracted_data.get('phones', []))
            st.metric("📱 Phones", phone_count)
            
        with col3:
            website_count = len(extracted_data.get('websites', []))
            st.metric("🌐 Websites", website_count)
            
        with col4:
            name_count = len(extracted_data.get('names', []))
            st.metric("👤 Names", name_count)
        
        # Display the results table
        st.subheader("📊 Extracted Data")
        
        # Add filters
        if not df.empty:
            col1, col2 = st.columns(2)
            
            with col1:
                # Filter by email validity if emails are present
                if 'Email_Valid' in df.columns:
                    filter_valid_emails = st.selectbox(
                        "Filter by email validity:",
                        ["All", "Valid only", "Invalid only"]
                    )
                    
                    if filter_valid_emails == "Valid only":
                        df = df[df['Email_Valid'] == True]
                    elif filter_valid_emails == "Invalid only":
                        df = df[df['Email_Valid'] == False]
            
            with col2:
                # Filter by phone validity if phones are present
                if 'Phone_Valid' in df.columns:
                    filter_valid_phones = st.selectbox(
                        "Filter by phone validity:",
                        ["All", "Valid only", "Invalid only"]
                    )
                    
                    if filter_valid_phones == "Valid only":
                        df = df[df['Phone_Valid'] == True]
                    elif filter_valid_phones == "Invalid only":
                        df = df[df['Phone_Valid'] == False]
        
        # Display filtered results
        if df.empty:
            st.warning("No data matches the selected filters.")
        else:
            st.dataframe(df, use_container_width=True)
            
            # Export options
            st.subheader("📥 Export Data")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                # CSV export
                csv_data = export_to_csv(df)
                st.download_button(
                    label="📄 Download as CSV",
                    data=csv_data,
                    file_name="extracted_leads.csv",
                    mime="text/csv"
                )
            
            with col2:
                # Excel export
                excel_data = export_to_excel(df)
                st.download_button(
                    label="📊 Download as Excel",
                    data=excel_data,
                    file_name="extracted_leads.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            
            with col3:
                # JSON export
                json_data = df.to_json(indent=2)
                st.download_button(
                    label="📋 Download as JSON",
                    data=json_data,
                    file_name="extracted_leads.json",
                    mime="application/json"
                )
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style="text-align: center; color: #666; padding: 2rem;">
            <p>🔍 Lead Extraction Tool | Built with Streamlit | 
            <a href="https://github.com" target="_blank">GitHub</a></p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
'''

with open('lead_extraction_tool/main.py', 'w') as f:
    f.write(main_py_content)

print("main.py created successfully!")
print(f"File size: {len(main_py_content)} characters")