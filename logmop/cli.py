'''logmop -- log cleaner CLI.'''

import sys
import re

PATTERNS = [
    (re.compile(r'\b\d{1,3}(?:\.\d{1,3}){3}\b'), '0.0.0.0'),
    (re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'), '<email-redacted>'),
]

def scrub(text: str) -> str:
    for pattern, replacement in PATTERNS:
        text = pattern.sub(replacement, text)
    return text

def main():
    data = sys.stdin.read()
    print(scrub(data), end='')
