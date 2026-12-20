
from pathlib import Path
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from urllib.parse import urlparse
import re
import csv

# Locate project and sample
project_dir = Path(__file__).resolve().parent.parent
email_path = project_dir / "sample" / "suspicious_email.eml"

output_dir = project_dir / "evidence" / "extracted_iocs"
output_dir.mkdir(parents=True, exist_ok=True)

# Read email
raw_email = email_path.read_bytes()

# Remove UTF-8 BOM if present
if raw_email.startswith(b"\xef\xbb\xbf"):
    raw_email = raw_email[3:]

msg = BytesParser(policy=policy.default).parsebytes(raw_email)

ioc_records = []

def add_ioc(indicator_type, value, context, assessment, note):
    if value:
        ioc_records.append({
            "Indicator Type": indicator_type,
            "Value": value,
            "Context": context,
            "Assessment": assessment,
            "Validation": note
        })

# Extract sender
from_name, sender = parseaddr(str(msg.get("From", "")))
sender_domain = sender.split("@")[-1] if "@" in sender else ""

add_ioc(
    "Sender Email",
    sender,
    "From header",
    "Suspicious identity",
    "Fabricated training address"
)

add_ioc(
    "Sender Domain",
    sender_domain,
    "From header",
    "Lookalike naming pattern",
    "Uses zero instead of letter o"
)

# Extract Reply-To
reply_name, reply_email = parseaddr(str(msg.get("Reply-To", "")))
reply_domain = reply_email.split("@")[-1] if "@" in reply_email else ""

add_ioc(
    "Reply-To Email",
    reply_email,
    "Reply-To header",
    "Domain mismatch",
    "Fabricated training address"
)

add_ioc(
    "Reply-To Domain",
    reply_domain,
    "Reply-To header",
    "Different from sender domain",
    "Fabricated training domain"
)

# Extract Return-Path
return_path = str(msg.get("Return-Path", "")).strip("<> ")
return_domain = return_path.split("@")[-1] if "@" in return_path else ""

add_ioc(
    "Return-Path",
    return_path,
    "Return-Path header",
    "For investigation",
    "Fabricated training address"
)

# Extract URLs from plain-text email body
body_part = msg.get_body(preferencelist=("plain",))

if body_part:
    body = body_part.get_content()
else:
    body = str(msg.get_payload())

urls = re.findall(r'https?://[^\s<>"\']+', body)

for url in urls:
    parsed = urlparse(url)
    add_ioc(
        "URL",
        url,
        "Email body",
        "Suspicious training URL",
        "Do not visit; reserved .test domain"
    )

    add_ioc(
        "URL Domain",
        parsed.hostname,
        "Extracted URL",
        "Brand impersonation pattern",
        "Reserved training domain"
    )

# Extract IP addresses from Received headers
for received in msg.get_all("Received", []):
    ip_addresses = re.findall(
        r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
        str(received)
    )

    for ip in ip_addresses:
        add_ioc(
            "IP Address",
            ip,
            "Received header",
            "Documentation address",
            "192.0.2.0/24 is reserved for documentation"
        )

# Extract reported authentication results
for result in msg.get_all("Authentication-Results", []):
    for mechanism in ["spf", "dkim", "dmarc"]:
        match = re.search(
            rf"\b{mechanism}=([a-zA-Z]+)",
            str(result),
            re.IGNORECASE
        )

        if match:
            add_ioc(
                "Authentication",
                f"{mechanism.upper()}={match.group(1).upper()}",
                "Authentication-Results header",
                "Reported failure",
                "Simulated result; not independently verified"
            )

# Generate CSV report
csv_path = output_dir / "ioc_report.csv"

with csv_path.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Indicator Type",
            "Value",
            "Context",
            "Assessment",
            "Validation"
        ]
    )
    writer.writeheader()
    writer.writerows(ioc_records)

# Generate readable text report
txt_path = output_dir / "ioc_report.txt"

with txt_path.open("w", encoding="utf-8") as file:
    file.write("PHISHING EMAIL IOC INVESTIGATION\n")
    file.write("=" * 60 + "\n\n")

    for record in ioc_records:
        file.write(f"Type: {record['Indicator Type']}\n")
        file.write(f"Value: {record['Value']}\n")
        file.write(f"Context: {record['Context']}\n")
        file.write(f"Assessment: {record['Assessment']}\n")
        file.write(f"Validation: {record['Validation']}\n")
        file.write("-" * 60 + "\n")

print("=" * 60)
print("       IOC EXTRACTION COMPLETED")
print("=" * 60)

print(f"\nTotal indicators extracted: {len(ioc_records)}")
print(f"\nCSV report: {csv_path}")
print(f"Text report: {txt_path}")

print("\nExtracted indicator types:")

for record in ioc_records:
    print(f"- {record['Indicator Type']}: {record['Value']}")

print("\nRemember: These are simulated training indicators.")
