# Runbook 03: Remote Hands & MDM Device Provisioning Checklist

## Purpose
Standardizes remote guidance when coordinating hardware swaps, peripheral setups, or corporate phone/tablet/scanner enrollments with an end user or on-site field technician.

## Pre-Call / Pre-Handoff Preparation
- [ ] Confirm asset serial number, IMEI (if cellular), and user assignment in asset tracking database.
- [ ] Verify device record exists in MDM and is assigned to the correct enrollment profile/group.
- [ ] Confirm user's Entra ID / M365 account and MFA method are active before starting setup.

## Live Remote Handoff Steps
1. **Physical & Power Verification:**
   - Confirm device is powered on, connected to reliable Wi-Fi/Ethernet, and peripherals (dock, monitors, scanner cradle) are seated securely.
2. **Out-of-Box / MDM Enrollment:**
   - Guide user or on-site technician through initial network connection and corporate sign-in prompt.
   - Confirm MDM management profile downloads and device checks into the MDM console.
3. **Core Application & Policy Validation:**
   - Verify required apps (Teams, Outlook, Authenticator, line-of-business scanner/POS tools) install automatically.
   - Confirm compliance status shows **Compliant** in MDM/Entra ID.
4. **User Sign-Off & Ticket Closure:**
   - Have end user send a test message in Teams or complete a test scan/login.
   - Record asset tag, serial number, and verification results in ServiceNow before closing.

## Escalation Criteria
- Device serial number is missing from automated enrollment or locked to a previous tenant/Apple ID.
- Hardware fails POST/boot diagnostics and requires warranty RMA replacement.