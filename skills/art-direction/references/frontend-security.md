# Front-end security

Mark each PASS, FAIL or NOT RUN. Never write "secure" for something you did not check.

## Input and output
- Put user text on the page with textContent or the framework's normal binding. Raw HTML insertion needs a maintained sanitiser and a reason.
- Check links built from user data. Allow https, mailto and tel only.
- The server validates type, length, range and format again, and rejects unknown fields.

## Secrets
- Everything sent to the browser is public, including variables with a public prefix such as NEXT_PUBLIC_ or VITE_.
- Search the built files, not only the source, for keys and private addresses.
- Database keys meant for browsers are safe only when row rules deny by default. Test with a second account.

## Access
- Hiding a button is not permission. The server checks the user on every request and every record.
- Try another user's ID in the address and in the request.

## Sessions
- Session cookies: Secure, HttpOnly, SameSite. Keep login tokens out of localStorage.
- Protect state-changing requests against forgery.
- Limit attempts on login, codes and forms.

## Third parties
- Every outside script can read the page. Remove the ones you do not need.
- Pin versions, host fonts and libraries yourself where the licence allows, and use integrity hashes for anything from a CDN.
- Load analytics after consent where the law asks for it.

## Headers
- Content-Security-Policy, starting in report-only mode. Avoid unsafe-inline for scripts.
- Strict-Transport-Security, X-Content-Type-Options nosniff, a referrer policy, a permissions policy, and frame-ancestors to stop hidden framing.

## Uploads
- Check size and real type on the server, rename the file, store it away from the site's own domain, never run it.

## Personal data
- Do not collect what you will not use. Consent boxes start empty.
- No personal data in addresses, analytics or logs.
- Say how long data is kept and build the deletion.
- Check the privacy law where the users live. This is a checklist, not legal advice.
