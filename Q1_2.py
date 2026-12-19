# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 1
# Question Number: 1.2

import re
from getpass import getpass


def mask_text(text):
    # Keep only the first character of email usernames and last 4 digits of phones.
    text = re.sub(r'([\w.+-])([\w.+-]*)(@[\w.-]+\.[A-Za-z]{2,})',
                  lambda m: m.group(1) + '*' * len(m.group(2)) + m.group(3),
                  text)
    return re.sub(r'\b\d{7,15}\b',
                  lambda m: '*' * (len(m.group()) - 4) + m.group()[-4:],
                  text)


def analyze_text(text):
    words = re.findall(r"\b\w+\b", text)
    sentences = [s for s in re.split(r'[.!?]+(?=\s|$)', text) if s.strip()]
    print("\n--- Text Forensics Report ---")
    print("Words:", len(words))
    print("Sentences:", len(sentences))
    print("Uppercase:", sum(c.isupper() for c in text))
    print("Lowercase:", sum(c.islower() for c in text))
    print("Digits:", sum(c.isdigit() for c in text))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
    print("Spaces:", sum(c.isspace() for c in text))
    print("Palindrome words:", [w for w in words
                                  if len(w) > 1 and w.lower() == w.lower()[::-1]])
    print("Reversed words:", " ".join(w[::-1] for w in words))
    print("Masked preview:", mask_text(text))


def audit_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Mixed uppercase and lowercase": any(c.isupper() for c in password)
        and any(c.islower() for c in password),
        "At least one digit": any(c.isdigit() for c in password),
        "At least one symbol": any(not c.isalnum() and not c.isspace()
                                   for c in password),
        "No spaces": not any(c.isspace() for c in password),
    }
    print("\n--- Password Policy Report ---")
    for rule, passed in rules.items():
        print(rule + ":", "PASS" if passed else "FAIL")
    print("Policy score:", sum(rules.values()), "/ 5")


if __name__ == "__main__":
    paragraph = input("Enter a paragraph (use fictional data): ")
    password = getpass("Enter a sample password, not a real one: ")
    analyze_text(paragraph)
    audit_password(password)
