# Email Header Analysis

## 1. Sender Information

- **From:** security@micros0ft-example.test
- **To:** employee@company.example
- **Reply-To:** support@account-check.example.test
- **Return-Path:** bounce@micros0ft-example.test

**Finding:**

The Reply-To domain differs from the sender domain. This may indicate an attempt to redirect replies to a separate address.

## 2. Sender Identity

**Finding:**

The sender domain uses the number `0` instead of the letter `o` in the word Microsoft.

This character substitution is a potential brand impersonation indicator.

## 3. Email Routing

- **Sending hostname:** mail.micros0ft-example.test
- **Reported IP:** 192.0.2.25
- **Receiving server:** mx.company.example

**Note:**

The IP address `192.0.2.25` belongs to the documentation-only TEST-NET-1 address range. It does not identify real-world malicious infrastructure.

## 4. Authentication Results

| Authentication Mechanism | Reported Result |
|---|---|
| SPF | FAIL |
| DKIM | FAIL |
| DMARC | FAIL |

**Note:**

These results are taken from the simulated Authentication-Results header. They have not been independently verified.

## 5. Initial Assessment

The simulated email contains multiple suspicious indicators, including a Reply-To mismatch, sender-domain character substitution, and reported authentication failures.

These observations support further investigation. Final classification will be determined after completing the remaining investigation stages.