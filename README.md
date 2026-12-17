# Kyrylo Tkach | Cybersecurity Portfolio

**Security Operations · Digital Forensics · Incident Response · Security Automation**

IT operations background and cybersecurity degree studies, with a focus on evidence-driven security investigations and reproducible technical analysis.

## Featured investigation exercises

| Case | Focus | Evidence type |
|---|---|---|
| [Authentication investigation](applied/reports/01.md) | Windows logon timeline | Synthetic event records |
| [Brute-force correlation](applied/reports/02.md) | Authentication sequence detection | Synthetic authentication records |
| [Phishing triage](applied/reports/03.md) | Header and link indicators | Synthetic indicators |
| [Disk artifact timeline](applied/reports/08.md) | Artifact reconstruction | Synthetic artifact records |
| [SOC automation](applied/reports/16.md) | Python correlation | Synthetic event records |
| [Incident response](applied/reports/18.md) | Cross-source triage | Synthetic alerts |

## Technical focus

- Security operations: alert triage, event correlation and detection logic.
- Digital forensics: artifact analysis and timeline reconstruction exercises.
- Incident response: evidence interpretation and containment planning.
- Automation: Python analysis, positive and negative controls, reproducible tests.

## Portfolio resources

- [All 18 investigation exercises](applied/README.md)
- [Development roadmap](PORTFOLIO.md)
- [Baseline training suite](training/README.md)
- [Methodology, provenance and validation status](METHODOLOGY.md)

## Reproduce the analysis

Requires Python 3. From the repository root:

```bash
python -m unittest discover -s applied -p 'test_*.py'
python applied/analyze.py
```

The applied suite includes 18 synthetic scenarios with positive and negative controls. Reference analysis results are available in [results.json](applied/results.json). Native tool execution and personal investigation validation remain development milestones.
