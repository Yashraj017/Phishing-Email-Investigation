
from pathlib import Path
from email import policy
from email.parser import BytesParser
import re

project_dir = Path(__file__).resolve().parent.parent
email_path = project_dir / "sample" / "suspicious_email.eml"

# Read the original email
raw_email = email_path.read_bytes()

# Remove UTF-8 BOM if present
if raw_email.startswith(b"\xef\xbb\xbf"):
    raw_email = raw_email[3:]

# Parse email headers
msg = BytesParser(policy=policy.default).parsebytes(raw_email)

print("=" * 60)
print("       EMAIL AUTHENTICATION ANALYSIS")
print("=" * 60)

results = msg.get_all("Authentication-Results", [])

if not results:
    print("No Authentication-Results header found.")
else:
    for result in results:
        print("\nReported authentication results:")

        for mechanism in ["spf", "dkim", "dmarc"]:
            match = re.search(
                rf"\b{mechanism}=([a-zA-Z]+)",
                str(result),
                re.IGNORECASE
            )

            if match:
                status = match.group(1).upper()
                print(f"{mechanism.upper()}: {status}")

                if status == "FAIL":
                    print("Observation: Authentication failure reported.")

                elif status == "PASS":
                    print("Observation: Authentication passed.")

                else:
                    print("Observation: Review authentication status.")

print("\n" + "=" * 60)
print("IMPORTANT:")
print("These results are reported by the sample header.")
print("They are not independently verified.")
print("=" * 60)
