# Remote IT Support & Endpoint Diagnostic Toolkit

Standardized Tier-1/2 troubleshooting runbooks and a lightweight Python endpoint diagnostic utility designed for distributed support teams, Microsoft 365 / Entra ID administration, and remote hardware coordination.

## Purpose
In a remote support environment, fast resolution depends on structured triage questions, repeatable verification steps, and clean escalation notes. This repository demonstrates:
- **Remote Triage & Communication:** Exact discovery questions to narrow down root causes over chat or voice without physical access.
- **Identity & Access Hygiene:** Step-by-step workflows for Entra ID, Active Directory, M365 licensing, and MFA issues.
- **Remote Hands Coordination:** Clear verification checklists when guiding end users or on-site technicians through device setups.
- **Automated Baseline Checks:** A zero-dependency Python script that gathers basic OS, DNS, gateway, and service reachability info into a pasteable ticket summary.

## Repository Contents
- `scripts/endpoint_health_check.py` — Cross-platform Python script that checks hostname, OS, IP configuration, DNS resolution, and reachability to key M365/identity endpoints, outputting a clean summary for ServiceNow tickets.
- `runbooks/01-m365-entra-mfa-lockout.md` — Triage and remediation for MFA loops, account lockouts, and Entra ID / AD sync mismatches.
- `runbooks/02-remote-vpn-network-connectivity.md` — Isolating home Wi-Fi/ISP faults vs. DNS issues vs. corporate VPN client failures.
- `runbooks/03-remote-hands-mdm-device-handoff.md` — Coordinating hardware swaps and MDM enrollment remotely with end users or on-site field staff.

## Usage
```bash
python3 scripts/endpoint_health_check.py