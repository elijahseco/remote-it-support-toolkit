# Runbook 01: M365 / Entra ID Sign-In & MFA Loop Triage

## Symptoms
- User receives repeated MFA prompts, "AADSTS" authentication errors, or "Your account has been locked" messages.
- User recently replaced their mobile device and lost access to Microsoft Authenticator.
- Password reset completed in Active Directory, but M365 web/desktop apps still reject credentials.

## Remote Triage Questions (Ask First)
1. "Does the sign-in fail in an Incognito/InPrivate browser window at `portal.office.com`, or only inside desktop apps like Outlook and Teams?"
2. "Did you recently get a new phone, change your phone number, or reset your password?"
3. "What is the exact error code or message displayed on the screen?"

## Step-by-Step Resolution
1. **Verify Account State (Entra ID & Active Directory):**
   - Confirm the account is enabled, not locked out in on-prem AD, and has no active risky sign-in flags in Entra ID.
   - Verify required M365 licenses are assigned and active.
2. **Isolate Browser Token vs. Identity Issue:**
   - Have the user test login in a private browser session. If private browsing works, clear cached browser cookies or re-authenticate the Windows/macOS work account under **Settings > Accounts > Access work or school**.
3. **Remediate MFA / Authenticator Lockout:**
   - Confirm user identity using approved secondary verification per security policy.
   - In Entra ID **Authentication methods**, select **Require re-register multifactor authentication** (or revoke MFA sessions) and guide the user live through enrolling their new device at `aka.ms/mfasetup`.
4. **Resolve Hybrid Sync Lag (If Applicable):**
   - If a recent AD password reset has not propagated, allow standard sync window or verify replication status before escalating.

## Escalation Criteria (Tier-3 / Identity Engineering)
- Account shows Conditional Access policy block that conflicts with user's approved role or location.
- Persistent `AADSTS` tenant-wide errors affecting multiple users in the same department.
- Suspected account compromise requiring immediate session revocation and security incident response.