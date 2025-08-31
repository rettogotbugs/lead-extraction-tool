# Create sample_data.txt
sample_data_content = '''Pizza Planet Restaurant, 123 Main Street, New York, NY 10001, +1-212-555-1234, contact@pizzaplanet.com, www.pizzaplanet.com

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

ABC Marketing Agency, Rachel Green - Account Manager, rgreen@abcmarketing.com, 159 Business Park Dr, Nashville, TN, Office: (615) 555-2020

TechStart Inc, Alex Chen - CTO, alex.chen@techstart.io, +1-650-555-8888, 1 Hacker Way, Palo Alto, CA 94301

Global Shipping Solutions, Maria Rodriguez - Operations Manager, mrodriguez@globalship.com, International: +44-20-7946-0958, 42 Fleet Street, London, UK

Crystal Clean Services, Bob Thompson, crystal.clean@services.net, (303) 555-WASH, 1428 Spruce Street, Boulder, CO 80302

Innovative Web Design, Lisa Park - Creative Director, lisa@innovativeweb.design, Mobile: 408.555.2020, San Jose, California

Mountain View Dental, Dr. James Wilson DDS, jwilson@mvdental.com, Appointment Line: (650) 555-BITE, 555 Castro Street, Mountain View, CA 94041

Premium Auto Sales, Carlos Garcia - Sales Manager, carlos@premiumauto.com, Direct: +1.305.555.CARS, 2100 Biscayne Blvd, Miami, FL 33137'''

with open('lead_extraction_tool/sample_data.txt', 'w') as f:
    f.write(sample_data_content)

print("sample_data.txt created successfully!")
print(f"File size: {len(sample_data_content)} characters")