# Create the extraction_engine.py - the core extraction logic
extraction_engine_content = '''"""
Lead Extraction Engine
Main module for extracting structured data from unstructured text.
"""

import re
import pandas as pd
import phonenumbers
from phonenumbers import carrier, geocoder
import tldextract
from typing import List, Dict, Any, Optional
from email_validator import validate_email, EmailNotValidError
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LeadExtractor:
    """
    Main class for extracting leads from unstructured text.
    Supports extraction of emails, phone numbers, names, addresses, and websites.
    """
    
    def __init__(self):
        # Regex patterns for different data types
        self.patterns = {
            'email': r'\\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Z|a-z]{2,}\\b',
            'phone': r'(?:\\+?\\d{1,3}[\\s\\-\\(\\)]?)?(?:\\(?\\d{2,4}\\)?[\\s\\-]?)?\\d{3,4}[\\s\\-]?\\d{4}',
            'website': r'https?://(?:[-\\w.])+(?:[:\\d]+)?(?:/(?:[\\w/_.])*(?:\\?(?:[\\w&=%.])*)?(?:#(?:[\\w.])*)?)?|www\\.(?:[-\\w.])+(?:[:\\d]+)?(?:/(?:[\\w/_.])*(?:\\?(?:[\\w&=%.])*)?(?:#(?:[\\w.])*)?)?',
            'name': r'\\b[A-Z][a-z]+ [A-Z][a-z]+\\b',
            'address': r'\\d+\\s+[\\w\\s,]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr|Court|Ct|Place|Pl|Way|Pkwy|Parkway|Circle|Cir)\\b[\\w\\s,]*',
            'business_name': r'\\b[A-Z][\\w\\s&\\'\\-]+(?:LLC|Inc|Corp|Co|Ltd|Company|Business|Enterprise|Services|Solutions|Group|Associates)\\b'
        }
        
    def extract_emails(self, text: str) -> List[Dict[str, Any]]:
        """Extract and validate email addresses from text."""
        emails = []
        matches = re.findall(self.patterns['email'], text, re.IGNORECASE)
        
        for match in matches:
            email_data = {
                'email': match.lower(),
                'valid': False,
                'domain': '',
                'type': 'unknown'
            }
            
            try:
                # Validate email
                validated = validate_email(match)
                email_data['email'] = validated.email
                email_data['valid'] = True
                
                # Extract domain info
                domain_parts = tldextract.extract(match)
                email_data['domain'] = f"{domain_parts.domain}.{domain_parts.suffix}"
                
                # Determine email type
                if domain_parts.domain in ['gmail', 'yahoo', 'hotmail', 'outlook']:
                    email_data['type'] = 'personal'
                else:
                    email_data['type'] = 'business'
                    
            except EmailNotValidError:
                email_data['valid'] = False
                
            emails.append(email_data)
            
        return emails
    
    def extract_phone_numbers(self, text: str) -> List[Dict[str, Any]]:
        """Extract and validate phone numbers from text."""
        phones = []
        matches = re.findall(self.patterns['phone'], text)
        
        for match in matches:
            # Clean the phone number
            cleaned = re.sub(r'[^\\d+]', '', match)
            if len(cleaned) < 7:  # Skip if too short
                continue
                
            phone_data = {
                'raw': match,
                'cleaned': cleaned,
                'valid': False,
                'country': '',
                'carrier': '',
                'type': 'unknown'
            }
            
            try:
                # Parse with phonenumbers library
                parsed = phonenumbers.parse(cleaned, None)
                if phonenumbers.is_valid_number(parsed):
                    phone_data['valid'] = True
                    phone_data['formatted'] = phonenumbers.format_number(
                        parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL
                    )
                    phone_data['country'] = geocoder.description_for_number(parsed, 'en')
                    phone_data['carrier'] = carrier.name_for_number(parsed, 'en')
                    
                    # Determine phone type
                    number_type = phonenumbers.number_type(parsed)
                    if number_type == phonenumbers.PhoneNumberType.MOBILE:
                        phone_data['type'] = 'mobile'
                    elif number_type == phonenumbers.PhoneNumberType.FIXED_LINE:
                        phone_data['type'] = 'landline'
                    else:
                        phone_data['type'] = 'unknown'
                        
            except Exception as e:
                logger.warning(f"Could not parse phone number {cleaned}: {e}")
                
            phones.append(phone_data)
            
        return phones
    
    def extract_websites(self, text: str) -> List[Dict[str, Any]]:
        """Extract website URLs from text."""
        websites = []
        matches = re.findall(self.patterns['website'], text, re.IGNORECASE)
        
        for match in matches:
            # Clean and format URL
            url = match.lower()
            if not url.startswith('http'):
                url = 'http://' + url
                
            # Extract domain info
            domain_parts = tldextract.extract(url)
            
            website_data = {
                'url': url,
                'domain': f"{domain_parts.domain}.{domain_parts.suffix}",
                'subdomain': domain_parts.subdomain,
                'tld': domain_parts.suffix
            }
            
            websites.append(website_data)
            
        return websites
    
    def extract_names(self, text: str) -> List[str]:
        """Extract potential names from text."""
        names = re.findall(self.patterns['name'], text)
        # Remove duplicates and common false positives
        filtered_names = []
        common_words = {'New York', 'Los Angeles', 'San Francisco', 'Las Vegas'}
        
        for name in names:
            if name not in common_words and name not in filtered_names:
                filtered_names.append(name)
                
        return filtered_names
    
    def extract_addresses(self, text: str) -> List[str]:
        """Extract potential addresses from text."""
        addresses = re.findall(self.patterns['address'], text, re.IGNORECASE)
        return list(set(addresses))  # Remove duplicates
    
    def extract_business_names(self, text: str) -> List[str]:
        """Extract potential business names from text."""
        business_names = re.findall(self.patterns['business_name'], text)
        return list(set(business_names))  # Remove duplicates
    
    def extract_all(self, text: str, fields: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Extract all selected fields from text.
        
        Args:
            text: Input text to extract from
            fields: List of fields to extract. If None, extracts all fields.
                   Options: ['emails', 'phones', 'websites', 'names', 'addresses', 'business_names']
        
        Returns:
            Dictionary containing extracted data for each field
        """
        if fields is None:
            fields = ['emails', 'phones', 'websites', 'names', 'addresses', 'business_names']
            
        results = {}
        
        if 'emails' in fields:
            results['emails'] = self.extract_emails(text)
            
        if 'phones' in fields:
            results['phones'] = self.extract_phone_numbers(text)
            
        if 'websites' in fields:
            results['websites'] = self.extract_websites(text)
            
        if 'names' in fields:
            results['names'] = self.extract_names(text)
            
        if 'addresses' in fields:
            results['addresses'] = self.extract_addresses(text)
            
        if 'business_names' in fields:
            results['business_names'] = self.extract_business_names(text)
            
        return results
    
    def to_dataframe(self, extracted_data: Dict[str, Any]) -> pd.DataFrame:
        """Convert extracted data to a pandas DataFrame for easy viewing and export."""
        rows = []
        
        # Get the maximum number of items across all categories
        max_items = 0
        for category, items in extracted_data.items():
            if isinstance(items, list):
                max_items = max(max_items, len(items))
        
        # Create rows
        for i in range(max_items):
            row = {}
            
            # Add emails
            if 'emails' in extracted_data and i < len(extracted_data['emails']):
                email = extracted_data['emails'][i]
                row['Email'] = email['email']
                row['Email_Valid'] = email['valid']
                row['Email_Domain'] = email['domain']
                row['Email_Type'] = email['type']
            else:
                row['Email'] = ''
                row['Email_Valid'] = ''
                row['Email_Domain'] = ''
                row['Email_Type'] = ''
            
            # Add phones
            if 'phones' in extracted_data and i < len(extracted_data['phones']):
                phone = extracted_data['phones'][i]
                row['Phone'] = phone.get('formatted', phone['raw'])
                row['Phone_Valid'] = phone['valid']
                row['Phone_Country'] = phone['country']
                row['Phone_Type'] = phone['type']
            else:
                row['Phone'] = ''
                row['Phone_Valid'] = ''
                row['Phone_Country'] = ''
                row['Phone_Type'] = ''
            
            # Add websites
            if 'websites' in extracted_data and i < len(extracted_data['websites']):
                website = extracted_data['websites'][i]
                row['Website'] = website['url']
                row['Website_Domain'] = website['domain']
            else:
                row['Website'] = ''
                row['Website_Domain'] = ''
            
            # Add names
            if 'names' in extracted_data and i < len(extracted_data['names']):
                row['Name'] = extracted_data['names'][i]
            else:
                row['Name'] = ''
            
            # Add addresses
            if 'addresses' in extracted_data and i < len(extracted_data['addresses']):
                row['Address'] = extracted_data['addresses'][i]
            else:
                row['Address'] = ''
            
            # Add business names
            if 'business_names' in extracted_data and i < len(extracted_data['business_names']):
                row['Business_Name'] = extracted_data['business_names'][i]
            else:
                row['Business_Name'] = ''
            
            rows.append(row)
        
        df = pd.DataFrame(rows)
        # Remove empty rows
        df = df.dropna(how='all').reset_index(drop=True)
        
        # Remove empty columns
        df = df.loc[:, (df != '').any(axis=0)]
        
        return df
'''

with open('lead_extraction_tool/extraction_engine.py', 'w') as f:
    f.write(extraction_engine_content)

print("extraction_engine.py created successfully!")
print(f"File size: {len(extraction_engine_content)} characters")