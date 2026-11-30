
import re

# Sample text
text = """
Name: John Smith
Email: john.smith@gmail.com
Phone: 09171234567
Age: 25
"""

# 1. Search for an email address
email_pattern = r"\b[\w.-]+@[\w.-]+\.\w+\b"
email = re.search(email_pattern, text)

if email:
    print("Email found:", email.group())

# 2. Find all numbers
numbers = re.findall(r"\d+", text)
print("Numbers found:", numbers)

# 3. Check if the text starts with a specific word
if re.match(r"Name:", text.strip()):
    print("Text starts with Name:")

# 4. Replace the phone number
updated_text = re.sub(r"\d{11}", "09XX-XXX-XXXX", text)
print("\nUpdated text:")
print(updated_text)

# 5. Find all words starting with J
words = re.findall(r"\bJ\w+", text)
print("Words starting with J:", words)
