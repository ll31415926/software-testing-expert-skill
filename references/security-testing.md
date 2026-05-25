# Security Testing Detailed Methodology

## Table of Contents
1. [Overview](#overview)
2. [OWASP Top 10 (2021)](#owasp-top-10-2021)
3. [Injection Attack Testing](#injection-attack-testing)
4. [Authentication and Authorization Testing](#authentication-and-authorization-testing)
5. [Data Security Testing](#data-security-testing)
6. [Configuration Security Testing](#configuration-security-testing)
7. [Business Logic Security Testing](#business-logic-security-testing)
8. [Security Testing Checklist](#security-testing-checklist)
9. [Vulnerability Rating Standards](#vulnerability-rating-standards)

---

## Overview

Security testing is a systematic process of identifying security vulnerabilities and risks in a system. This guide is based on OWASP (Open Web Application Security Project) standards, combined with industry best practices, to provide a comprehensive security testing methodology.

Core principles of security testing:
- **Defense in Depth**: Do not rely on a single security measure
- **Principle of Least Privilege**: Grant only the minimum necessary permissions
- **Deny by Default**: Deny all access by default, explicitly allow
- **Fail Securely**: System enters a secure state upon failure

---

## OWASP Top 10 (2021)

| Rank | Risk | Description | Testing Focus |
|------|------|-------------|---------------|
| A01 | Broken Access Control | Restrictions on authenticated users are not properly enforced | IDOR, privilege escalation, CORS configuration |
| A02 | Cryptographic Failures | Sensitive data lacks protection | Transport encryption, storage encryption, key management |
| A03 | Injection | Untrusted data executed as commands | SQL injection, XSS, command injection |
| A04 | Insecure Design | Design flaws lacking security controls | Threat modeling, business logic vulnerabilities |
| A05 | Security Misconfiguration | Insecure default configurations | Security headers, error messages, debug mode |
| A06 | Vulnerable and Outdated Components | Using components with known vulnerabilities | Dependency audit, CVE checks |
| A07 | Identification and Authentication Failures | Weaknesses in authentication mechanisms | Weak passwords, session management, brute force |
| A08 | Software and Data Integrity Failures | Code and data without integrity verification | CI/CD security, deserialization |
| A09 | Security Logging and Monitoring Failures | Insufficient security monitoring | Log recording, alerting mechanisms |
| A10 | Server-Side Request Forgery | Server-side makes unintended requests | SSRF detection, URL allowlists |

---

## Injection Attack Testing

### SQL Injection

```
Detection methods:

1. Error-based detection:
   Input: ' OR 1=1 --
   Input: " OR "" = "
   Input: 1' OR '1'='1

2. Boolean-based blind injection:
   Input: 1 AND 1=1 (normal)
   Input: 1 AND 1=2 (abnormal)
   Compare differences between the two responses

3. Time-based blind injection:
   Input: 1; WAITFOR DELAY '0:0:5' --
   Input: 1 AND SLEEP(5) --
   Observe response delay

4. Union query injection:
   Input: 1 UNION SELECT username, password FROM users --

Code review focus:
- String-concatenated SQL statements
- Not using parameterized queries
- ORM raw queries
- Dynamic SQL in stored procedures
```

### XSS (Cross-Site Scripting)

```
Detection methods:

1. Reflected XSS:
   Inject scripts in URL parameters:
   <script>alert('XSS')</script>
   <img src=x onerror=alert('XSS')>
   <svg onload=alert('XSS')>

2. Stored XSS:
   Inject scripts in persisted fields:
   Username, comments, bio, etc.

3. DOM-based XSS:
   Check client-side JavaScript for:
   - document.write()
   - innerHTML
   - eval()
   - location.href
   - setTimeout/setInterval (string arguments)

Bypass techniques (for testing defense effectiveness):
- Mixed case: <ScRiPt>
- Encoding bypass: &#60;script&#62;
- Event attributes: <img src=x onerror=...>
- SVG: <svg/onload=...>
```

### Command Injection

```
Detection methods:

Attempt at input points that may execute system commands:
- ; ls -la
- | cat /etc/passwd
- `whoami`
- $(id)
- & dir

Common attack surfaces:
- File operations (filename parameters)
- Network tools (ping/traceroute)
- Image processing (ImageMagick)
- PDF generation
- Email sending (header injection)
```

---

## Authentication and Authorization Testing

### Authentication Testing

```
1. Password policy testing:
   [ ] Are weak passwords allowed (123456, password, etc.)
   [ ] Is there a minimum length requirement (recommended >= 8 characters)
   [ ] Is complexity required (upper/lowercase + numbers + special characters)
   [ ] Are common password dictionaries checked
   [ ] Is there a password expiration policy

2. Brute force protection:
   [ ] Is there a login failure count limit
   [ ] Is there an account lockout mechanism
   [ ] Is there a CAPTCHA
   [ ] Is there a login delay (exponential backoff)
   [ ] Is there an anomalous login alert

3. Session management testing:
   [ ] Is Session ID sufficiently random (entropy)
   [ ] Is Session ID exposed in URLs
   [ ] Does logout properly destroy the Session
   [ ] Does Session have a timeout mechanism
   [ ] Is Session fixation attack protection supported
   [ ] Are Cookies set with HttpOnly/Secure/SameSite

4. JWT security testing:
   [ ] Can the algorithm be tampered with (alg:none attack)
   [ ] Is the secret key strong enough
   [ ] Is the signature verified
   [ ] Does the Token have an expiration time
   [ ] Is Token revocation supported
   [ ] Is sensitive information stored in plaintext in the Payload
```

### Authorization Testing

```
1. Horizontal privilege escalation (IDOR):
   [ ] Can modifying resource ID access other users' data
   [ ] Is the user ID in API paths validated
   [ ] Do batch operations check all target permissions

2. Vertical privilege escalation:
   [ ] Can a regular user access admin interfaces
   [ ] Are role permissions verified on the server side
   [ ] Can feature flags be bypassed on the client side

3. Permission model testing:
   [ ] Are permission checks executed on every request
   [ ] Are permission checks on the server side, not client side
   [ ] Is access denied by default
   [ ] Do permission changes take effect immediately
```

---

## Data Security Testing

```
1. Transport security:
   [ ] Is HTTPS enforced
   [ ] Is TLS version >= 1.2
   [ ] Is the certificate valid
   [ ] Is HSTS enabled
   [ ] Is mixed content blocked

2. Storage security:
   [ ] Are passwords hashed using bcrypt/scrypt/Argon2
   [ ] Is sensitive data (ID numbers/bank cards) encrypted at rest
   [ ] Are encryption keys stored separately from data
   [ ] Is database encryption enabled (TDE)
   [ ] Is backup data encrypted

3. Log security:
   [ ] Do logs contain passwords/tokens
   [ ] Do logs contain full credit card numbers
   [ ] Do logs contain personal privacy information
   [ ] Is log access permission-controlled
   [ ] Do logs have tamper-proof mechanisms

4. Data masking:
   [ ] Are sensitive fields masked in API responses
   [ ] Do error messages leak internal data
   [ ] Do debug interfaces return sensitive data
   [ ] Is data masked in export functionality
```

---

## Configuration Security Testing

```
1. HTTP security response headers:
   [ ] X-Content-Type-Options: nosniff
   [ ] X-Frame-Options: DENY/SAMEORIGIN
   [ ] X-XSS-Protection: 1; mode=block
   [ ] Content-Security-Policy
   [ ] Strict-Transport-Security
   [ ] Referrer-Policy
   [ ] Permissions-Policy

2. Error handling:
   [ ] Are detailed errors disabled in production
   [ ] Are stack traces exposed to users
   [ ] Do 404 pages leak server information
   [ ] Do 500 errors leak internal paths

3. Default configurations:
   [ ] Have default passwords been changed
   [ ] Have default ports been changed
   [ ] Have sample/test pages been removed
   [ ] Is admin panel IP-restricted
   [ ] Is debug mode disabled

4. CORS configuration:
   [ ] Is Access-Control-Allow-Origin too permissive
   [ ] Are cross-origin requests with credentials allowed
   [ ] Are preflight requests handled correctly

5. Dependency security:
   [ ] Are there known CVE vulnerabilities
   [ ] Are deprecated packages being used
   [ ] Are dependency versions locked
   [ ] Are dependencies updated regularly
```

---

## Business Logic Security Testing

```
1. Amount/quantity tampering:
   [ ] Can price be modified to a negative number
   [ ] Can quantity be modified to 0 or negative
   [ ] Can minimum/maximum limits be bypassed
   [ ] Can the same request be submitted repeatedly

2. Race conditions:
   [ ] Are concurrent transfers handled correctly
   [ ] Can coupons be used multiple times
   [ ] Is inventory deduction protected against concurrency
   [ ] Is there rate limiting on voting/liking

3. Process bypass:
   [ ] Can payment be skipped to obtain goods
   [ ] Can approval be skipped to execute operations
   [ ] Can approval status be modified
   [ ] Can completed operations be replayed

4. Information disclosure:
   [ ] User enumeration (registration/login prompts)
   [ ] Predictable order numbers
   [ ] Enumerable user IDs
   [ ] Search results leak other users' data
```

---

## Security Testing Checklist

### Quick Security Audit Checklist

```markdown
## Authentication Security
- [ ] Password strength policy
- [ ] Multi-factor authentication
- [ ] Login failure lockout
- [ ] Session timeout
- [ ] Secure password reset

## Authorization Security
- [ ] Principle of least privilege
- [ ] Horizontal privilege escalation protection
- [ ] Vertical privilege escalation protection
- [ ] API permission verification

## Input Validation
- [ ] Server-side input validation
- [ ] SQL injection protection
- [ ] XSS protection
- [ ] Command injection protection
- [ ] File upload validation

## Data Protection
- [ ] Transport encryption
- [ ] Storage encryption
- [ ] Password hashing
- [ ] Log masking
- [ ] Data backup encryption

## Configuration Security
- [ ] Security response headers
- [ ] Error handling
- [ ] Default configuration changes
- [ ] CORS policy
- [ ] Dependency security

## Business Logic
- [ ] Amount/quantity validation
- [ ] Race condition protection
- [ ] Process integrity
- [ ] Rate limiting
```

---

## Vulnerability Rating Standards

### CVSS 3.1 Scoring Framework

| Rating | CVSS Score | Description | Example |
|--------|-----------|-------------|---------|
| **Critical** | 9.0-10.0 | Remotely exploitable, no authentication required, affects entire system | RCE, SQL injection exporting all data |
| **High** | 7.0-8.9 | Requires some conditions, significant impact | Authentication bypass, stored XSS |
| **Medium** | 4.0-6.9 | Requires specific conditions, limited impact | Reflected XSS, CSRF |
| **Low** | 0.1-3.9 | Minimal impact, difficult to exploit | Information disclosure (non-sensitive) |
| **Info** | 0 | Does not constitute a security risk | Configuration suggestions, best practices |

### Vulnerability Report Elements

```markdown
### Security Vulnerability Report

**Vulnerability ID**: SEC-[Number]
**Vulnerability Title**: [Concise description]
**Severity**: Critical / High / Medium / Low / Info
**CVSS Score**: [0-10]
**Vulnerability Type**: [OWASP classification]
**Impact Scope**: [Affected components/users]

**Detailed Description**:
[Technical principle and impact analysis of the vulnerability]

**Reproduction Steps**:
1. [Step 1]
2. [Step 2]
3. [Step 3]

**PoC (Proof of Concept)**:
[Specific attack code or request]

**Fix Recommendation**:
[Specific fix approach and code examples]

**Reference Links**:
[CVE number/OWASP link/security advisory]
```
