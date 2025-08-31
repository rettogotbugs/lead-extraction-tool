# Create test_extraction.py - unit tests
test_content = '''"""
Unit tests for the Lead Extraction Tool
"""

import unittest
import sys
import os

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from extraction_engine import LeadExtractor
from utils import deduplicate_data, validate_extraction_results, clean_text_input

class TestLeadExtractor(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.extractor = LeadExtractor()
        self.sample_text = """
        Contact John Smith at john.smith@example.com or call +1-555-123-4567.
        Visit our website at https://example.com for more info.
        Our office is located at 123 Main Street, New York, NY.
        You can also reach Sarah Johnson at sarah@gmail.com or (555) 987-6543.
        """
    
    def test_email_extraction(self):
        """Test email extraction functionality."""
        emails = self.extractor.extract_emails(self.sample_text)
        
        # Should find 2 emails
        self.assertEqual(len(emails), 2)
        
        # Check if emails are extracted correctly
        email_addresses = [email['email'] for email in emails]
        self.assertIn('john.smith@example.com', email_addresses)
        self.assertIn('sarah@gmail.com', email_addresses)
        
        # Check email types
        for email in emails:
            if email['email'] == 'john.smith@example.com':
                self.assertEqual(email['type'], 'business')
            elif email['email'] == 'sarah@gmail.com':
                self.assertEqual(email['type'], 'personal')
    
    def test_phone_extraction(self):
        """Test phone number extraction functionality."""
        phones = self.extractor.extract_phone_numbers(self.sample_text)
        
        # Should find at least 2 phone numbers
        self.assertGreaterEqual(len(phones), 2)
        
        # Check if phones are in the results
        phone_numbers = [phone['raw'] for phone in phones]
        self.assertTrue(any('+1-555-123-4567' in phone for phone in phone_numbers))
        self.assertTrue(any('(555) 987-6543' in phone for phone in phone_numbers))
    
    def test_website_extraction(self):
        """Test website URL extraction functionality."""
        websites = self.extractor.extract_websites(self.sample_text)
        
        # Should find 1 website
        self.assertEqual(len(websites), 1)
        
        # Check if website is extracted correctly
        self.assertEqual(websites[0]['domain'], 'example.com')
    
    def test_name_extraction(self):
        """Test name extraction functionality."""
        names = self.extractor.extract_names(self.sample_text)
        
        # Should find at least 2 names
        self.assertGreaterEqual(len(names), 2)
        
        # Check if names are extracted correctly
        self.assertIn('John Smith', names)
        self.assertIn('Sarah Johnson', names)
    
    def test_extract_all(self):
        """Test the extract_all method."""
        fields = ['emails', 'phones', 'websites', 'names']
        results = self.extractor.extract_all(self.sample_text, fields)
        
        # Check that all requested fields are in results
        for field in fields:
            self.assertIn(field, results)
        
        # Check that results contain data
        self.assertGreater(len(results['emails']), 0)
        self.assertGreater(len(results['phones']), 0)
        self.assertGreater(len(results['websites']), 0)
        self.assertGreater(len(results['names']), 0)
    
    def test_to_dataframe(self):
        """Test DataFrame conversion."""
        extracted_data = self.extractor.extract_all(self.sample_text)
        df = self.extractor.to_dataframe(extracted_data)
        
        # DataFrame should not be empty
        self.assertFalse(df.empty)
        
        # Should have the expected columns based on extracted data
        if extracted_data.get('emails'):
            self.assertIn('Email', df.columns)
        if extracted_data.get('phones'):
            self.assertIn('Phone', df.columns)

class TestUtils(unittest.TestCase):
    
    def test_deduplicate_data(self):
        """Test data deduplication functionality."""
        # Create sample data with duplicates
        sample_data = {
            'emails': [
                {'email': 'test@example.com', 'valid': True},
                {'email': 'test@example.com', 'valid': True},  # Duplicate
                {'email': 'another@example.com', 'valid': True}
            ],
            'phones': [
                {'raw': '555-1234', 'cleaned': '5551234'},
                {'raw': '555-1234', 'cleaned': '5551234'},  # Duplicate
                {'raw': '555-5678', 'cleaned': '5555678'}
            ],
            'names': ['John Smith', 'John Smith', 'Jane Doe']  # With duplicate
        }
        
        deduped = deduplicate_data(sample_data)
        
        # Check that duplicates are removed
        self.assertEqual(len(deduped['emails']), 2)
        self.assertEqual(len(deduped['phones']), 2)
        self.assertEqual(len(deduped['names']), 2)
    
    def test_validate_extraction_results(self):
        """Test validation of extraction results."""
        sample_data = {
            'emails': [
                {'email': 'valid@example.com', 'valid': True},
                {'email': 'invalid@', 'valid': False}
            ],
            'phones': [
                {'raw': '555-1234', 'valid': True},
                {'raw': 'invalid', 'valid': False}
            ]
        }
        
        stats = validate_extraction_results(sample_data)
        
        # Check statistics
        self.assertEqual(stats['valid_emails'], 1)
        self.assertEqual(stats['invalid_emails'], 1)
        self.assertEqual(stats['valid_phones'], 1)
        self.assertEqual(stats['invalid_phones'], 1)
        self.assertEqual(stats['total_items'], 4)
    
    def test_clean_text_input(self):
        """Test text cleaning functionality."""
        messy_text = "  This   is\\ta\\nmessy\\r\\ntext  with   extra   spaces  .  "
        cleaned = clean_text_input(messy_text)
        
        # Should remove extra whitespace and normalize
        self.assertNotIn('\\n', cleaned)
        self.assertNotIn('\\t', cleaned)
        self.assertNotIn('\\r', cleaned)
        self.assertFalse(cleaned.startswith(' '))
        self.assertFalse(cleaned.endswith(' '))

class TestRegexPatterns(unittest.TestCase):
    """Test individual regex patterns used in extraction."""
    
    def setUp(self):
        self.extractor = LeadExtractor()
    
    def test_email_pattern(self):
        """Test email regex pattern."""
        import re
        pattern = self.extractor.patterns['email']
        
        # Valid emails
        valid_emails = [
            'test@example.com',
            'user.name@domain.co.uk',
            'user+tag@example.org',
            'user123@test-domain.com'
        ]
        
        for email in valid_emails:
            self.assertTrue(re.search(pattern, email), f"Failed to match valid email: {email}")
        
        # Invalid emails (should not match)
        invalid_emails = [
            'invalid.email',
            '@domain.com',
            'user@',
            'user..name@domain.com'
        ]
        
        for email in invalid_emails:
            self.assertFalse(re.search(pattern, email), f"Incorrectly matched invalid email: {email}")
    
    def test_phone_pattern(self):
        """Test phone number regex pattern."""
        import re
        pattern = self.extractor.patterns['phone']
        
        # Valid phone numbers
        valid_phones = [
            '+1-555-123-4567',
            '(555) 123-4567',
            '555.123.4567',
            '555-123-4567',
            '+44 20 7946 0958'
        ]
        
        for phone in valid_phones:
            self.assertTrue(re.search(pattern, phone), f"Failed to match valid phone: {phone}")

if __name__ == '__main__':
    # Run the tests
    unittest.main(verbosity=2)
'''

with open('lead_extraction_tool/tests/test_extraction.py', 'w') as f:
    f.write(test_content)

print("test_extraction.py created successfully!")
print(f"File size: {len(test_content)} characters")