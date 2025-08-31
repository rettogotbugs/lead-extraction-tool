#!/usr/bin/env python3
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
    print("\n")

    # Extract data
    print("🚀 Extracting data...")
    results = extractor.extract_all(sample_text)

    # Remove duplicates
    print("🔄 Removing duplicates...")
    results = deduplicate_data(results)

    # Display results
    print("\n📊 EXTRACTION RESULTS")
    print("=" * 50)

    # Emails
    if results.get('emails'):
        print("\n📧 EMAIL ADDRESSES:")
        print("-" * 20)
        for i, email in enumerate(results['emails'], 1):
            status = "✅ Valid" if email['valid'] else "❌ Invalid"
            print(f"{i}. {email['email']} ({status}, {email['type']}, {email['domain']})")

    # Phones
    if results.get('phones'):
        print("\n📱 PHONE NUMBERS:")
        print("-" * 18)
        for i, phone in enumerate(results['phones'], 1):
            status = "✅ Valid" if phone['valid'] else "❌ Invalid"
            formatted = phone.get('formatted', phone['raw'])
            country = phone.get('country', 'Unknown')
            print(f"{i}. {formatted} ({status}, {country})")

    # Websites
    if results.get('websites'):
        print("\n🌐 WEBSITES:")
        print("-" * 12)
        for i, website in enumerate(results['websites'], 1):
            print(f"{i}. {website['url']} (Domain: {website['domain']})")

    # Names
    if results.get('names'):
        print("\n👤 NAMES:")
        print("-" * 8)
        for i, name in enumerate(results['names'], 1):
            print(f"{i}. {name}")

    # Addresses
    if results.get('addresses'):
        print("\n🏠 ADDRESSES:")
        print("-" * 12)
        for i, address in enumerate(results['addresses'], 1):
            print(f"{i}. {address}")

    # Business names
    if results.get('business_names'):
        print("\n🏢 BUSINESS NAMES:")
        print("-" * 17)
        for i, business in enumerate(results['business_names'], 1):
            print(f"{i}. {business}")

    # Create summary report
    print("\n")
    print("📈 SUMMARY REPORT")
    print("=" * 50)
    summary = create_summary_report(results)
    print(summary)

    # Convert to DataFrame and show
    print("📊 DATA TABLE")
    print("=" * 50)
    df = extractor.to_dataframe(results)
    print(df.to_string(index=False))

    print("\n✅ Demo completed!")
    print("\n💡 To run the full web application:")
    print("   python run.py")
    print("   or")
    print("   streamlit run main.py")

if __name__ == "__main__":
    try:
        main()
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("\n💡 Make sure you have installed all dependencies:")
        print("   pip install -r requirements.txt")
        print("\n📦 You may also need to install the spaCy model:")
        print("   python -m spacy download en_core_web_sm")
    except Exception as e:
        print(f"❌ Error: {e}")
