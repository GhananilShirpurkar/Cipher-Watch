# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| `0.1.x` (`main`) | ✅ Active support |

## Scope

Security issues we take especially seriously include:
- Authentication, JWT, or multi-tenant organization isolation bypasses (`backend/user_auth.py`, `backend/routes/`)
- Agent token spoofing or enrollment vulnerabilities (`backend/routes/agent_routes.py`, `backend/auth_utils.py`)
- Violations of the **Zero-Payload Privacy Boundary** (accidental capture or leakage of file contents, keystrokes, clipboard text, or screen pixels)
- SQL injection, XSS in the React dashboard or HTML alert emails, or privilege escalation in the Linux endpoint daemon

## Reporting a Vulnerability

**Please do NOT open a public GitHub issue for security vulnerabilities.**

Instead, please report security issues privately using **GitHub Security Advisories**:
1. Go to the repository's **Security** tab → **Advisories** → **Report a vulnerability**.
2. Provide a clear description, reproduction steps, affected files/endpoints, and potential impact.

We aim to acknowledge reports within **48 hours** and provide an assessment or remediation timeline within **7 days**.
