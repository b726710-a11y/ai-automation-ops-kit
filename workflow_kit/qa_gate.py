import re

PATTERNS = [
    ('github_token', re.compile(r'\bgh[pousr]_[A-Za-z0-9]{20,}\b')),
    ('api_secret', re.compile(r'\bsk-(?:live|test)[A-Za-z0-9_-]{16,}\b')),
    ('private_key', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),
]

def scan_for_secrets(text: str) -> list[str]:
    return [name for name, pat in PATTERNS if pat.search(text)]
