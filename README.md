# Phishing Email Investigation – Header & Indicator Analysis

## Project Overview

This project demonstrates a beginner-level phishing email investigation using email header analysis, authentication-result review, URL inspection, and Indicators of Compromise (IOC) extraction.

The objective is to understand how suspicious email characteristics can be identified and documented using Python scripts and a simulated email sample.

**Note:** This is an educational lab project. The email, domains, authentication results, and indicators are fabricated for training purposes. No real malicious email or infrastructure was investigated.

## Project Objectives

- Understand the structure of email headers.
- Examine sender, Reply-To, and Return-Path information.
- Interpret SPF, DKIM, and DMARC results.
- Identify suspicious sender and URL patterns.
- Extract potential Indicators of Compromise (IOCs).
- Automate basic email analysis using Python.
- Document investigation findings and evidence.

## Lab Environment

| Component | Details |
|---|---|
| Host Operating System | Windows 11 |
| Scripting Language | Python 3.14.11 |
| Terminal | Windows PowerShell |
| Editor | Visual Studio Code |
| Email Format | `.eml` |
| Analysis Type | Static analysis of a simulated email |

## Tools and Technologies

- **Python:** Email parsing and IOC extraction.
- **PowerShell:** Script execution and output management.
- **Visual Studio Code:** Code editing and documentation.
- **Email headers:** Sender, routing, and authentication analysis.

## Project Structure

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
│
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

## Investigation Workflow

### 1. Simulated Email Creation

Created a fabricated suspicious email sample in `.eml` format containing sender details, email headers, authentication results, and a suspicious URL.

### 2. Email Header Analysis

Examined important header fields:

- From
- To
- Reply-To
- Return-Path
- Received
- Message-ID

The analysis identified a lookalike sender domain and a Reply-To domain mismatch.

### 3. Email Authentication Analysis

Reviewed the SPF, DKIM, and DMARC results included in the simulated email header.

| Mechanism | Simulated Result |
|---|---|
| SPF | FAIL |
| DKIM | FAIL |
| DMARC | FAIL |

These are values in the fabricated sample and were not independently verified through DNS or a trusted receiving mail server.

### 4. URL and Domain Analysis

Examined the URL:

`https://micros0ft-example.test/verify`

The domain contains a lookalike naming pattern, using the number `0` in place of the letter `o`.

The `.test` domain is reserved for testing and is not evidence of a real malicious website.

### 5. IOC Extraction

Developed Python scripts to extract and organize indicators, including:

- Sender email address
- Sender domain
- Reply-To email address
- Reply-To domain
- Return-Path
- URL
- URL domain
- IP address
- Authentication results

The extracted indicators were saved in TXT and CSV formats.

## Identified Investigation Indicators

| Indicator | Observation |
|---|---|
| Sender identity | Lookalike domain pattern |
| Reply-To | Different domain from sender |
| SPF | Simulated failure |
| DKIM | Simulated failure |
| DMARC | Simulated failure |
| URL | Lookalike domain pattern |
| Email language | Urgent account suspension warning |
| IP address | Documentation-only address |

The IP address `192.0.2.25` belongs to the documentation-only TEST-NET-1 range. It does not represent verified malicious infrastructure.

## Python Scripts

| Script | Purpose |
|---|---|
| `email_header_parser.py` | Parses and extracts email header information |
| `authentication_analyzer.py` | Displays SPF, DKIM, and DMARC results from the sample |
| `url_extractor.py` | Extracts and analyzes URLs and domains |
| `ioc_extractor.py` | Collects and organizes investigation indicators |

## How to Run the Project

### Prerequisites

- Windows 10/11
- Python installed
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```powershell
git clone https://github.com/Yashraj017/Phishing-Email-Investigation
```

### Step 2: Navigate to the project folder

```powershell
cd Phishing-Email-Investigation
```

### Step 3: Run the analysis scripts

```powershell
python .\scripts\email_header_parser.py
```

```powershell
python .\scripts\authentication_analyzer.py
```

```powershell
python .\scripts\url_extractor.py
```

```powershell
python .\scripts\ioc_extractor.py
```

Generated evidence and reports are stored in the `evidence/` directory.

## Screenshots and Evidence

The `evidence/screenshots/` directory contains screenshots documenting:

- Project setup and simulated email creation
- Email sample and raw header information
- Header extraction and Python analysis
- Authentication analysis
- URL extraction
- IOC extraction

Additional analysis outputs are available in the `evidence/headers/` and `evidence/extracted_iocs/` directories.

## Key Learning Outcomes

Through this project, I practised:

- Understanding email header structures.
- Recognizing common phishing indicators.
- Reviewing SPF, DKIM, and DMARC authentication results.
- Identifying suspicious sender and Reply-To mismatches.
- Extracting and organizing IOCs using Python.
- Creating structured investigation documentation.
- Understanding the limitations of static email analysis.

## Important Limitations

- This project uses a fabricated email sample.
- All `.test` domains are reserved for testing.
- `192.0.2.25` is a documentation-only IP address.
- Authentication results are simulated and not independently verified.
- No real malicious infrastructure was contacted.
- The analysis demonstrates an educational workflow and does not establish that a real email or domain is malicious.

## Conclusion

This beginner-level project provided practical exposure to phishing email investigation through header inspection, authentication-result review, URL analysis, and IOC extraction.

It demonstrates how basic Python automation can support the initial stages of email security analysis and help organize evidence for further investigation.

---

**Project Series:** Beginner Cybersecurity Project Series  
**Project:** Part 3 – Phishing Email Investigation: Header & Indicator Analysis  
**Category:** Email Security | Phishing Analysis | Python Automation