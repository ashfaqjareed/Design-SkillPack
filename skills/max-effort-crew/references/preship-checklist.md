# Pre-ship checklist

Run before anything is published, deployed, or handed to real users.
Mark each item PASS, FAIL, or NOT RUN. Report what actually happened. Do not write "secure" or "compliant" for anything you did not check.
Ask before installing or running any tool. Test only on the user's own project, on local or staging, with fake data.

## 1. Secrets and config
- No keys, tokens, or passwords in code, history, logs, or client bundles.
- Secrets live in environment variables or a secrets manager.
- The ignore file excludes env files.
- Tool ideas: gitleaks, trufflehog.

## 2. Dependencies
- Audit for known vulnerabilities (npm audit, pip-audit, or the stack's equivalent).
- Remove unused packages. Pin versions. Commit the lockfile.
- Check licenses are compatible with how you ship.

## 3. Code and input
- Validate and sanitize all input on the server.
- Parameterized queries only. No string-built SQL.
- Encode output to stop script injection (XSS).
- Guard against request forgery (CSRF) and server-side request forgery (SSRF).
- File uploads: check type and size, store outside the web root, never execute.
- Tool ideas: semgrep, the language's linter, unit tests.

## 4. Auth and sessions
- Passwords hashed with a modern algorithm (argon2, bcrypt, scrypt).
- Session cookies: Secure, HttpOnly, SameSite.
- Token expiry and rotation. Rate limit logins. Lock out brute force.
- Every protected route checks permission on the server, not only in the UI.

## 5. Transport and headers
- HTTPS everywhere, redirect HTTP.
- Set CSP, HSTS, X-Content-Type-Options, a referrer policy, and a frame policy.
- CORS: list exact origins. Never allow all origins with credentials.
- Check headers with the browser network panel or a header checking site.

## 6. Abuse and reliability
- Rate limiting and request size limits.
- Timeouts, retries with backoff, and idempotent writes for payments or orders.
- Errors show a safe message to users and details only in logs.
- Logs never contain secrets or personal data.

## 7. Data and privacy
- Collect the minimum. Say why in plain words.
- Encrypt at rest where the host supports it. Back up. Test a restore.
- Cookie and tracking consent where required.
- Offer a way to delete or export a person's data.

## 8. Legal and compliance (checklist only, not legal advice)
- Privacy law that applies to your users. Examples: Sri Lanka Personal Data Protection Act No. 9 of 2022, EU GDPR, UK GDPR, California CCPA. Check the current text and which one applies.
- Consumer and e-commerce rules: clear prices, refund policy, contact details.
- Copyright and licenses: fonts, images, music, code, and AI output you reuse.
- Accessibility rules that apply to your market.
- Recommend a qualified lawyer for anything high-stakes.

## 9. Quality
- Build passes. Tests pass. No console errors.
- Accessibility pass: keyboard, contrast, labels, alt text.
- Performance pass: page weight, image sizes, Core Web Vitals.
- Works on a real phone and a slow connection.
- SEO basics: title, description, sitemap, canonical, indexable.

## 10. Release safety
- Staging first. Rollback plan ready.
- Health check and monitoring on.
- Backups verified.
- Domain and mail setup: SPF, DKIM, DMARC on sending domains.

## Report format

| Area | Status | Evidence | Fix |
|---|---|---|---|
| Secrets | PASS / FAIL / NOT RUN | what you ran or saw | what to change |

Risks: list each with a mitigation.
Verdict: proceed, proceed with caution, or stop.
