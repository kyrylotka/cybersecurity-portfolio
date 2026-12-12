# Synthetic baseline exercises

AI-generated fixtures and code. All 18 cases were evaluated using equivalent JavaScript threshold logic; all matched the expected boundary and high records. Python execution is not yet verified. These are simplified baseline models, not full investigations or tool-specific labs. Run `python training/analyze.py` and `python training/test_analyze.py` locally. The learner has not yet executed or validated these exercises.

- 01 Windows log triage: Failed logon records; not proof of compromise.
- 02 Brute force: Account/source five-minute bucket reaches threshold.
- 03 Phishing: SPF failure indicator; forwarding can cause false positives.
- 04 Traffic analysis: High DNS query count in a fixed window.
- 05 Ransomware tabletop: Burst of file renames; benign bulk operations possible.
- 06 Sentinel query model: Authentication threshold model; KQL engine not executed.
- 07 Splunk query model: Authentication threshold model; SPL engine not executed.
- 08 Disk artifact model: Synthetic deleted-file metadata; no disk image parsed.
- 09 Memory artifact model: Synthetic process metadata; no memory image parsed.
- 10 USB artifact model: Synthetic connection metadata; no proof of file copying.
- 11 AD audit model: Synthetic account inactivity threshold.
- 12 Vulnerability triage: Synthetic finding severity threshold; no live scan.
- 13 Threat intelligence: Synthetic indicator match; attribution not established.
- 14 PowerShell detection: Synthetic encoded-command flag; not proof of maliciousness.
- 15 IDS triage: Synthetic alert aggregation; no PCAP parsed.
- 16 SOC automation: CSV threshold automation.
- 17 ISO control gap model: Synthetic missing control evidence; not certification audit.
- 18 Incident response tabletop: Synthetic multi-signal triage; not a real incident.