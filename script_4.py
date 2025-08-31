# Create the utils.py - utility functions
utils_content = '''"""
Utility functions for the Lead Extraction Tool
"""

import pandas as pd
import io
from typing import Dict, Any, List

def export_to_csv(df: pd.DataFrame) -> str:
    """Export DataFrame to CSV format."""
    return df.to_csv(index=False)

def export_to_excel(df: pd.DataFrame) -> bytes:
    """Export DataFrame to Excel format."""
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, sheet_name='Extracted_Leads', index=False)
        
        # Get the xlsxwriter workbook and worksheet objects
        workbook = writer.book
        worksheet = writer.sheets['Extracted_Leads']
        
        # Add some formatting
        header_format = workbook.add_format({
            'bold': True,
            'text_wrap': True,
            'valign': 'top',
            'fg_color': '#D7E4BC',
            'border': 1
        })
        
        # Write the column headers with the defined format
        for col_num, value in enumerate(df.columns.values):
            worksheet.write(0, col_num, value, header_format)
        
        # Auto-adjust column widths
        for i, col in enumerate(df.columns):
            column_len = max(
                df[col].astype(str).str.len().max(),
                len(str(col))
            ) + 2
            worksheet.set_column(i, i, min(column_len, 30))
    
    return output.getvalue()

def deduplicate_data(extracted_data: Dict[str, Any]) -> Dict[str, Any]:
    """Remove duplicates from extracted data."""
    deduped = {}
    
    for category, items in extracted_data.items():
        if category == 'emails':
            # Deduplicate emails by email address
            seen_emails = set()
            deduped_emails = []
            for email in items:
                if email['email'] not in seen_emails:
                    seen_emails.add(email['email'])
                    deduped_emails.append(email)
            deduped[category] = deduped_emails
            
        elif category == 'phones':
            # Deduplicate phones by cleaned number
            seen_phones = set()
            deduped_phones = []
            for phone in items:
                clean_key = phone.get('cleaned', phone['raw'])
                if clean_key not in seen_phones:
                    seen_phones.add(clean_key)
                    deduped_phones.append(phone)
            deduped[category] = deduped_phones
            
        elif category == 'websites':
            # Deduplicate websites by URL
            seen_urls = set()
            deduped_websites = []
            for website in items:
                if website['url'] not in seen_urls:
                    seen_urls.add(website['url'])
                    deduped_websites.append(website)
            deduped[category] = deduped_websites
            
        else:
            # For simple lists (names, addresses, business_names)
            if isinstance(items, list):
                deduped[category] = list(dict.fromkeys(items))  # Preserve order while removing duplicates
            else:
                deduped[category] = items
    
    return deduped

def get_sample_data() -> str:
    """Return sample data for testing the extraction tool."""
    return """Pizza Planet Restaurant, 123 Main Street, New York, NY 10001, +1-212-555-1234, contact@pizzaplanet.com, www.pizzaplanet.com

Joe's Plumbing Services LLC, 456 Elm Street, Chicago, IL 60601, +1-773-222-9876, info@joesplumbing.com

Sarah Johnson, Marketing Manager at TechCorp Inc, sarah.johnson@techcorp.com, (555) 123-4567, 789 Oak Avenue, San Francisco, CA

Mike Wilson Real Estate, 321 Pine Road, Boston, MA, mike@wilsonrealty.com, +1 617-555-0123, https://wilsonrealty.com

ACME Consulting Group, John Smith - CEO, 654 Maple Drive, Los Angeles, CA 90210, john.smith@acmeconsulting.biz, Tel: 323.555.7890

Green Valley Medical Center, Dr. Emily Davis, 987 Cedar Lane, Seattle, WA, edavis@greenvalleymed.org, Phone: (206) 555-3456

Downtown Auto Repair, Tony Rodriguez, 147 First Street, Miami, FL 33101, tony@downtownauto.net, 305-555-6789

Jennifer Lee - Freelance Designer, jen.lee@design-studio.com, Mobile: +1-404-555-2468, Atlanta, GA

BlueTech Solutions Inc, Customer Service: support@bluetech.com, Sales: 1-800-BLUE-TEC, 258 Technology Blvd, Austin, TX

Maria Garcia Photography, maria@garciaphoto.com, (713) 555-8901, Houston, Texas

Restaurant Supply Co, 369 Industrial Way, Denver, CO, orders@restaurantsupply.com, Fax: 303-555-4567

David Kim - Software Developer, david.kim@webdev.io, +82-10-1234-5678, Seoul Office

Quick Delivery Service, 852 Commerce Street, Phoenix, AZ, quickdelivery@email.com, 24/7 Hotline: 602-555-FAST

ABC Marketing Agency, Rachel Green - Account Manager, rgreen@abcmarketing.com, 159 Business Park Dr, Nashville, TN, Office: (615) 555-2020"""

def validate_extraction_results(extracted_data: Dict[str, Any]) -> Dict[str, Any]:
    """Validate and provide statistics on extraction results."""
    stats = {
        'total_items': 0,
        'valid_emails': 0,
        'invalid_emails': 0,
        'valid_phones': 0,
        'invalid_phones': 0,
        'categories': {}
    }
    
    for category, items in extracted_data.items():
        if isinstance(items, list):
            stats['categories'][category] = len(items)
            stats['total_items'] += len(items)
            
            # Count valid/invalid items
            if category == 'emails':
                for email in items:
                    if email.get('valid', False):
                        stats['valid_emails'] += 1
                    else:
                        stats['invalid_emails'] += 1
                        
            elif category == 'phones':
                for phone in items:
                    if phone.get('valid', False):
                        stats['valid_phones'] += 1
                    else:
                        stats['invalid_phones'] += 1
    
    return stats

def clean_text_input(text: str) -> str:
    """Clean and preprocess text input for better extraction."""
    import re
    
    # Remove excessive whitespace
    text = re.sub(r'\\s+', ' ', text)
    
    # Fix common formatting issues
    text = text.replace('\\n', ' ')
    text = text.replace('\\t', ' ')
    text = text.replace('\\r', ' ')
    
    # Remove extra spaces around punctuation
    text = re.sub(r'\\s*([,.;:!?])\\s*', r'\\1 ', text)
    
    return text.strip()

def format_phone_number(phone: str, country_code: str = None) -> str:
    """Format phone number for display."""
    import phonenumbers
    
    try:
        parsed = phonenumbers.parse(phone, country_code)
        return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
    except:
        return phone

def extract_domain_info(url: str) -> Dict[str, str]:
    """Extract detailed domain information from URL."""
    import tldextract
    
    parts = tldextract.extract(url)
    return {
        'domain': parts.domain,
        'subdomain': parts.subdomain,
        'suffix': parts.suffix,
        'full_domain': f"{parts.domain}.{parts.suffix}" if parts.domain and parts.suffix else url
    }

def get_email_type(email: str) -> str:
    """Determine if email is personal or business."""
    personal_domains = {
        'gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 
        'aol.com', 'icloud.com', 'live.com', 'msn.com'
    }
    
    domain = email.split('@')[1].lower() if '@' in email else ''
    return 'personal' if domain in personal_domains else 'business'

def create_summary_report(extracted_data: Dict[str, Any]) -> str:
    """Create a text summary of extraction results."""
    stats = validate_extraction_results(extracted_data)
    
    report = []
    report.append("=== LEAD EXTRACTION SUMMARY ===\\n")
    
    report.append(f"Total items extracted: {stats['total_items']}\\n")
    
    for category, count in stats['categories'].items():
        category_name = category.replace('_', ' ').title()
        report.append(f"{category_name}: {count}")
    
    report.append("")
    
    # Email statistics
    if stats['valid_emails'] > 0 or stats['invalid_emails'] > 0:
        total_emails = stats['valid_emails'] + stats['invalid_emails']
        report.append(f"Email Validation:")
        report.append(f"  Valid: {stats['valid_emails']} ({stats['valid_emails']/total_emails*100:.1f}%)")
        report.append(f"  Invalid: {stats['invalid_emails']} ({stats['invalid_emails']/total_emails*100:.1f}%)")
        report.append("")
    
    # Phone statistics
    if stats['valid_phones'] > 0 or stats['invalid_phones'] > 0:
        total_phones = stats['valid_phones'] + stats['invalid_phones']
        report.append(f"Phone Validation:")
        report.append(f"  Valid: {stats['valid_phones']} ({stats['valid_phones']/total_phones*100:.1f}%)")
        report.append(f"  Invalid: {stats['invalid_phones']} ({stats['invalid_phones']/total_phones*100:.1f}%)")
        report.append("")
    
    return "\\n".join(report)
'''

with open('lead_extraction_tool/utils.py', 'w') as f:
    f.write(utils_content)

print("utils.py created successfully!")
print(f"File size: {len(utils_content)} characters")