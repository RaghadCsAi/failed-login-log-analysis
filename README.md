# Failed Login Log Analysis

## Summary
Analyzed authentication logs to detect possible brute force activity.

## Findings
- 6 failed login attempts were detected.
- IP 185.220.10.5 made 5 failed attempts.
- The admin account was targeted 4 times.
- Successful logins came from internal IPs.

## Conclusion
The repeated failed attempts from one external IP indicate a possible brute force attack.

## Recommendations
- Block the suspicious IP.
- Enable MFA.
- Set account lockout after repeated failures.
- Monitor authentication logs continuously.

## Tools
Python, Log Analysis, MITRE ATT&CK: T1110 Brute Force