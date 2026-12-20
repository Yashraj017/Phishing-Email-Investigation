
from pathlib import Path
from email import policy
from email.parser import BytesParser

# Automatically locate the project directory
project_dir = Path(__file__).resolve().parent.parent

# Locate the sample email
email_path = project_dir / "sample" / "suspicious_email.eml"

print("=" * 60)
print("       PHISHING EMAIL HEADER ANALYSIS")
print("=" * 60)

# Check whether the sample exists
if not email_path.exists():
    print(f"ERROR: Email file not found: {email_path}")
    raise SystemExit(1)

# Read the email and remove a possible UTF-8 BOM
raw_email = email_path.read_bytes()

if raw_email.startswith(b"\xef\xbb\xbf"):
    raw_email = raw_email[3:]

if not raw_email.strip():
    print("ERROR: Sample email is empty.")
    raise SystemExit(1)

# Parse the email
msg = BytesParser(policy=policy.default).parsebytes(raw_email)

# Extract important headers
headers = [
    "From",
    "To",
    "Reply-To",
    "Return-Path",
    "Subject",
    "Date",
    "Message-ID"
]

print("\nEMAIL HEADER INFORMATION")

for header in headers:
    value = msg.get(header, "Not Available")
    print(f"{header}: {value}")

# Display Received headers
print("\n" + "=" * 60)
print("EMAIL ROUTING INFORMATION")
print("=" * 60)

for received in msg.get_all("Received", []):
    print(received)

# Display authentication results
print("\n" + "=" * 60)
print("EMAIL AUTHENTICATION RESULTS")
print("=" * 60)

for result in msg.get_all("Authentication-Results", []):
    print(result)

print("\n" + "=" * 60)
print("HEADER ANALYSIS COMPLETED")
print("=" * 60)
