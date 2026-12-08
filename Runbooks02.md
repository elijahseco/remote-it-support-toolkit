# Runbook 02: Remote User Network & VPN Connectivity Triage

## Symptoms
- Remote user cannot reach internal file shares, intranet apps, or VDI/jump hosts.
- VPN client hangs at "Connecting," drops repeatedly, or connects without passing internal traffic.
- General internet works, or nothing loads at all.

## Remote Triage Questions (Ask First)
1. "Can you load a standard public website like `example.com` while disconnected from the VPN?"
2. "Are you connected over Wi-Fi or wired Ethernet, and are you working from your usual home network or traveling (hotel, hotspot, cafe)?"
3. "Run `endpoint_health_check.py` (or share the VPN error message) so we can check DNS and gateway status."

## Step-by-Step Resolution
1. **Separate Local ISP/Wi-Fi from VPN Issues:**
   - If public sites fail while disconnected, have the user reboot their router/modem, toggle Wi-Fi, or test a mobile hotspot to confirm local ISP outage.
2. **Check DNS & Captive Portals:**
   - If on hotel/public Wi-Fi, open a non-HTTPS page to clear any captive portal login before launching the VPN.
   - Flush local DNS cache (`ipconfig /flushdns` on Windows or `sudo dscacheutil -flushcache` on macOS) and retest.
3. **Reset VPN Client State:**
   - Fully quit the VPN client, verify system clock/time zone is accurate (clock skew breaks TLS/SAML handshakes), and reconnect.
   - Re-authenticate SSO prompt if token expired.
4. **Verify Split-Tunnel / Internal Routing:**
   - Once connected, test ping/nslookup against an internal host to confirm internal DNS resolution over the tunnel.

## Escalation Criteria (Network Engineering)
- Multiple remote users report simultaneous VPN gateway timeouts.
- VPN connects cleanly and assigns a valid tunnel IP, but specific internal subnets remain unreachable across multiple users.