# Phishing Email Investigation Report
## Header and Indicator Analysis

**Project:** Phishing Email Investigation – Header & Indicator Analysis  
**Investigation Type:** Simulated Phishing Email Analysis  
**Operating System:** Windows 11  
**Terminal:** Windows PowerShell  
**Programming Language:** Python 3.14.11  
**Project Level:** Beginner  
**Environment:** Local training environment  

---

## 1. Executive Summary

This project demonstrates a beginner-level phishing email investigation using a simulated email sample.

The investigation focuses on examining email headers, reviewing reported authentication results, extracting URLs and domains, and identifying potential Indicators of Compromise (IOCs).

The simulated email impersonates Microsoft Account Security and uses an urgent account suspension warning to encourage the recipient to complete an account verification process.

Multiple suspicious characteristics were identified, including sender-domain character substitution, a Reply-To mismatch, simulated SPF/DKIM/DMARC failures, and a suspicious verification URL.

All email addresses, domains, and authentication results used in this project are fabricated for educational purposes. No real malicious infrastructure was investigated.

## 2. Project Objectives

The main objectives were:

- Understand the structure of email headers.
- Identify suspicious sender information.
- Examine email routing information.
- Understand SPF, DKIM, and DMARC authentication results.
- Extract URLs and domains from an email.
- Identify and document potential IOCs.
- Recognize common phishing and social engineering indicators.
- Develop basic email investigation skills using Python.

## 3. Lab Environment and Tools

| Component | Configuration |
|---|---|
| Host Operating System | Windows 11 |
| Terminal | PowerShell |
| Programming Language | Python 3.14.11 |
| Email Sample | Simulated `.eml` file |
| Email Parsing | Python email library |
| URL Extraction | Python |
| IOC Extraction | Python |
| Documentation | Markdown |
| Evidence Capture | Windows Snipping Tool |

All analysis was performed locally using the simulated email sample.

## 4. Simulated Email Overview

The investigation used a fabricated email representing a Microsoft account suspension notification.

### Email Details

| Field | Value |
|---|---|
| From | security@micros0ft-example.test |
| To | employee@company.example |
| Reply-To | support@account-check.example.test |
| Return-Path | bounce@micros0ft-example.test |
| Subject | Urgent: Your Account Will Be Suspended |
| Date | Fri, 18 Dec 2026 10:30:00 +0530 |
| Message-ID | training-20261218-001@micros0ft-example.test |

### Email Scenario

The email claims that unusual activity has been detected on the recipient's Microsoft account.

It warns that the account may be suspended unless the recipient completes verification immediately.

The message includes a verification URL and an alternative email address for replies.

This scenario was created to demonstrate common phishing characteristics.

## 5. Email Header Analysis

The email header was examined using a custom Python script named `email_header_parser.py`.

### Findings

**Sender Information**

The sender domain uses `micros0ft` instead of `microsoft`, replacing the letter `o` with the number `0`.

This is a potential brand impersonation indicator.

**Reply-To Mismatch**

The sender domain is `micros0ft-example.test`, whereas the Reply-To domain is `account-check.example.test`.

This difference may indicate an attempt to redirect replies to another address.

**Return-Path**

The Return-Path domain matches the sender domain in the simulated sample.

**Email Routing**

- Sending hostname: mail.micros0ft-example.test
- Reported IP: 192.0.2.25
- Receiving server: mx.company.example

The reported IP belongs to the documentation-only TEST-NET-1 address range.

## 6. Email Authentication Analysis

The simulated Authentication-Results header contains the following results:

| Mechanism | Reported Result | Observation |
|---|---|---|
| SPF | FAIL | Authentication failure reported |
| DKIM | FAIL | Authentication failure reported |
| DMARC | FAIL | Authentication failure reported |

### SPF

Sender Policy Framework helps receiving mail servers evaluate whether a sending server is authorized to send email for a domain.

The sample header reports an SPF failure.

### DKIM

DomainKeys Identified Mail uses cryptographic signatures to help verify email integrity and the signing domain's identity.

The sample header reports a DKIM failure.

### DMARC

Domain-based Message Authentication, Reporting and Conformance evaluates alignment between the visible From domain and authenticated SPF and/or DKIM identities, along with the domain's policy.

The sample header reports a DMARC failure.

**Evidence limitation:** These authentication results are simulated values taken from the sample header. They have not been independently verified through live authentication checks.

## 7. URL and Domain Investigation

The URL was extracted from the email body using the Python script `url_extractor.py`.

### Extracted URL

`https://micros0ft-example.test/verify`

| Property | Extracted Value |
|---|---|
| Protocol | HTTPS |
| Domain | micros0ft-example.test |
| Path | /verify |

### Findings

- The domain uses character substitution to imitate the Microsoft brand.
- The URL path is consistent with the account verification theme.
- HTTPS does not independently establish that a domain or website is legitimate.
- The `.test` domain is reserved for testing.

No live website was visited, and no real-world domain reputation was established.

## 8. Indicator of Compromise (IOC) Extraction

The Python script `ioc_extractor.py` was used to extract and organize the indicators.

### Extracted Indicators

| IOC Type | Value | Assessment |
|---|---|---|
| Sender Email | security@micros0ft-example.test | Suspicious identity |
| Sender Domain | micros0ft-example.test | Lookalike naming pattern |
| Reply-To Email | support@account-check.example.test | Reply-To mismatch |
| Reply-To Domain | account-check.example.test | Different from sender domain |
| Return-Path | bounce@micros0ft-example.test | Matches sender domain |
| URL | https://micros0ft-example.test/verify | Suspicious training URL |
| URL Domain | micros0ft-example.test | Brand impersonation pattern |
| IP Address | 192.0.2.25 | Documentation address |
| SPF | FAIL | Simulated result |
| DKIM | FAIL | Simulated result |
| DMARC | FAIL | Simulated result |

The extracted indicators were saved in:

- `evidence/extracted_iocs/ioc_report.csv`
- `evidence/extracted_iocs/ioc_report.txt`

## 9. Identified Phishing Indicators

The investigation identified the following characteristics:

1. **Sender Impersonation:** Character substitution in the sender domain.
2. **Reply-To Mismatch:** The Reply-To domain differs from the sender domain.
3. **Authentication Warnings:** SPF, DKIM, and DMARC failures are reported in the simulated header.
4. **Suspicious URL:** The email contains a lookalike account verification URL.
5. **Social Engineering:** Urgent account suspension language encourages immediate action.
6. **Brand Impersonation:** The sender identity and URL imitate Microsoft.

## 10. Risk Assessment

| Indicator | Potential Concern |
|---|---|
| Sender-domain impersonation | Recipient may mistake the sender for a legitimate brand |
| Reply-To mismatch | Replies may be directed to a different address |
| Authentication failures | Sender identity and authentication require scrutiny |
| Suspicious URL | Recipient may be encouraged to visit an impersonating website |
| Urgency-based messaging | Recipient may act without verifying the request |

**Overall Assessment:** The simulated email contains multiple characteristics associated with phishing attempts.

This is an educational assessment of fabricated data, not a confirmed real-world security incident.

## 11. Recommended Security Practices

- Verify the sender's email address and domain carefully.
- Avoid opening suspicious links or attachments.
- Do not respond to unexpected account suspension warnings without independent verification.
- Access account services through their official websites or applications.
- Examine Reply-To and Return-Path information during email investigations.
- Evaluate authentication results in the context of a trusted receiving mail server.
- Preserve suspicious emails and their headers for further investigation.
- Report suspected phishing emails through the organization's approved security reporting process.

## 12. Evidence and Project Files

The project evidence is organized into the following directories:

```text
Phishing-Email-Investigation/
│
├── analysis/
│   ├── authentication_analysis.md
│   ├── email_header_analysis.md
│   ├── phishing_indicators.md
│   └── url_domain_analysis.md
│
├── evidence/
│   ├── extracted_iocs/
│   │   ├── ioc_report.csv
│   │   ├── ioc_report.txt
│   │   └── url_analysis.txt
│   │
│   ├── headers/
│   │   ├── authentication_results.txt
│   │   └── header_analysis.txt
│   │
│   └── screenshots/
│       └── Investigation screenshots
│
├── references/
│
├── reports/
│   └── Phishing_Email_Investigation_Report.md
│
├── sample/
│   └── suspicious_email.eml
│
├── scripts/
│   ├── authentication_analyzer.py
│   ├── email_header_parser.py
│   ├── ioc_extractor.py
│   └── url_extractor.py
│
└── README.md
```

## 13. Evidence Limitations

The following limitations apply to this investigation:

- The email is a fabricated cybersecurity training sample.
- All `.test` domains are reserved for testing.
- The IP address `192.0.2.25` is reserved for documentation.
- SPF, DKIM, and DMARC results are simulated.
- No live domain reputation checks were performed.
- No real malicious website or infrastructure was contacted.
- The investigation demonstrates basic analysis techniques and does not establish a real security incident.

## 14. Conclusion

This project provided practical experience in analyzing a simulated phishing email using Python and PowerShell.

The investigation covered email header parsing, authentication-result examination, URL and domain extraction, and IOC identification.

Multiple phishing characteristics were identified and documented. The project also demonstrated why investigators must validate evidence and understand its limitations before making a final security assessment.

The exercise strengthened foundational knowledge of email security, phishing indicators, and basic investigation workflows.

---

**Project Status:** Completed as a simulated beginner-level investigation.

**Investigation Classification:** Simulated phishing email with multiple phishing indicators.

**Note:** All sample data is fabricated for educational purposes.