# Secure Logging Pipeline (PII Redaction)

ITIS 3200 | Course Project #19

## Project Overview

This project demonstrates how insecure application logging can
expose personally identifiable information (PII), including email
addresses, IP addresses, and passwords.

The application uses a centralized logging filter to protect
sensitive information before it is written to log files.

## Features

- Broken and secure logging modes
- Email pseudonymization using HMAC-SHA256
- IP address masking
- Password and secret exclusion
- Centralized logging filter
- Automated demonstration comparing both logging modes

## Threat Model

Individuals with access to application log files, such as operations
staff or third-party logging services, may encounter sensitive user
information that they should not have access to.

The goal is to reduce sensitive information exposure while preserving
useful information for monitoring and debugging.

## Security Mechanisms

Primary mechanism: central redaction filter (complete mediation). Supporting mechanism: HMAC-SHA256 pseudonymization of emails.

| Sensitive Data | Protection Method |
| --- | --- |
| Email addresses | HMAC-SHA256 with a secret key |
| IPv4 addresses | Last octet replaced with `x` |
| Passwords | Completely excluded |
| Tokens | Excluded when recognized |
| Secrets | Excluded when recognized |

HMAC allows the application to generate the same identifier for
the same normalized email when using the same secret key. This
allows user activity to be correlated without storing raw emails.

## Group Personalization

Group personalization seed:

(43 + 38 + 94 + 52) mod 5 = 2

Our implemented policy uses HMAC-based email pseudonymization,
IPv4 masking, and secret exclusion.

## Technologies Used

- Python
- Flask
- HMAC-SHA256
- Python Logging
- Git and GitHub


## Running the Demonstration

The demonstration automatically starts the application in broken
and secure modes, submits a login request, and displays the
resulting log files.

**Setup (one time):** install Flask first.

- Windows: `py -m pip install flask`
- macOS / Linux: `python3 -m pip install flask`


### macOS / Linux

```bash
python3 demo.py
```

### Windows

```bash
py demo.py
```


## Why Centralized Redaction Matters

Instead of requiring developers to manually remove sensitive
information from every logging statement, the application applies
a centralized filter before messages are written to disk.

This reduces the risk of accidental sensitive information exposure
and provides a single location for managing redaction rules.

## Limitations

- The application is an educational demonstration and does not
  perform real authentication.
- IP masking currently supports IPv4 only.
- Secret detection depends on recognized field names and formatting.
- Unrecognized sensitive fields may bypass the filter.
- Truncated HMAC identifiers may produce collisions.
- The demonstration generates a new secret key on each run.
- Existing sensitive logs are not automatically sanitized.

## Future Improvements

- Support IPv6 addresses.
- Use structured logging and field allowlists.
- Improve sensitive field detection.
- Implement secure key management.
- Add automated security tests.

## References

OWASP Logging Cheat Sheet:
https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html

Python Logging Documentation:
https://docs.python.org/3/library/logging.html

Python HMAC Documentation:
https://docs.python.org/3/library/hmac.html
