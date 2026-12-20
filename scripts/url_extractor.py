
from pathlib import Path
from email import policy
from email.parser import BytesParser
from email.utils import getaddresses
from urllib.parse import urlparse
import re

project_dir = Path(__file__).resolve().parent.parent
email_path = project_dir / "sample" / "suspicious_email.eml"

raw_email = email_path.read_bytes()

# Remove UTF-8 BOM if present
if raw_email.startswith(b"\xef\xbb\xbf"):
    raw_email = raw_email[3:]

msg = BytesParser(policy=policy.default).parsebytes(raw_email)

# Extract email body
body = msg.get_body(preferencelist=("plain",))

if body:
    email_body = body.get_content()
else:
    email_body = str(msg.get_payload())

# Extract URLs
urls = re.findall(r'https?://[^\s<>"\']+', email_body)

print("=" * 60)
print("       URL AND DOMAIN INVESTIGATION")
print("=" * 60)

print("\nEXTRACTED URLS")

domains = set()

for url in urls:
    parsed = urlparse(url)
    domain = parsed.hostname

    print(f"\nURL: {url}")
    print(f"Domain: {domain}")
    print(f"Protocol: {parsed.scheme}")
    print(f"Path: {parsed.path}")

    if domain:
        domains.add(domain)

print("\n" + "=" * 60)
print("EXTRACTED DOMAINS")
print("=" * 60)

for domain in sorted(domains):
    print(domain)

print("\n" + "=" * 60)
print("URL EXTRACTION COMPLETED")
print("=" * 60)
