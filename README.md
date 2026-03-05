# ISO 27001:2022 Compliance Checker

A command-line tool for conducting ISO 27001:2022 gap assessments, covering all 93 Annex A controls and 25 mandatory clause requirements (Clauses 4–10).

Built by **Md Rahat Rahman Akas** — ISO 27001:2022 Lead Auditor | GRC & SOC Operations Specialist

---

## Features

| Feature | Description |
|---|---|
| Full Control Coverage | All 93 Annex A controls + Clauses 4–10 (25 requirements) — 118 total |
| Risk Posture Rating | Automatically classifies risk as Critical, High, Moderate, or Low |
| Status Tracking | Mark each control as Compliant, Partial, Non-Compliant, or N/A |
| Live Scoring | Real-time compliance score with colour-coded progress bar |
| Persistent State | Progress auto-saved to JSON — resume anytime |
| Audit Notes | Add audit notes to any control during assessment |
| Report Export | Generate a structured stakeholder-ready text report |
| Filtered Review | Filter controls by status (e.g. Non-Compliant only) |
| Zero Dependencies | Runs on Python 3.10+ with standard library only |

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/mdrahatrahmanakas/iso27001-compliance-checker.git
cd iso27001-compliance-checker

# Run the tool
python3 main.py
```

**Requirements:** Python 3.10 or higher. No additional packages required.

---

## Project Structure

```
iso27001-compliance-checker/
├── main.py                      # CLI entry point and menu system
├── checker.py                   # Core logic: state management, scoring, status
├── report_generator.py          # Compliance report generation
├── requirements.txt             # No external dependencies
├── data/
│   ├── __init__.py
│   ├── controls.py              # All ISO 27001:2022 clauses and Annex A controls
│   └── compliance_state.json   # Auto-generated: saved assessment progress
└── reports/
    └── iso27001_report_*.txt   # Auto-generated: exported assessment reports
```

---

## Usage

On first launch, you will be prompted to enter your organization name and auditor name. These details appear on all exported reports and can be updated at any time from the main menu.

**Main Menu Options**

| Option | Action |
|---|---|
| 1 | Start or continue an assessment |
| 2 | Review controls with optional status filter |
| 3 | Export a compliance report to `reports/` |
| 4 | Update organization and auditor information |
| 5 | Reset all assessment data |
| 0 | Exit |

**During Assessment**

For each control, select a status and optionally add an audit note. Progress is saved automatically after every entry.

| Key | Status |
|---|---|
| 1 | Compliant |
| 2 | Partial |
| 3 | Non-Compliant |
| 4 | Not Applicable |
| s | Skip |
| b | Go back one control |
| q | Return to main menu |

---

## Dashboard Preview

```
+------------------------------------------------------------------+
|         ISO 27001:2022  COMPLIANCE CHECKER                      |
|         Gap Assessment & Audit Management Tool  v2.0            |
+------------------------------------------------------------------+

  Organization  : Acme Corporation
  Auditor       : Md Rahat Rahman Akas
  Assessment    : Started 2026-03-01   Last updated 2026-03-04 14:32

  ----------------------------------------------------------------

  COMPLIANCE SCORE    ████████████████████░░░░░░░░░░░░░░░░░░░░░  50.0%
  RISK POSTURE        HIGH RISK

  COVERAGE            45.2% assessed  (53 of 118 controls)

  22  Compliant        9  Partial       14  Non-Compliant
   8  Not Applicable  64  Pending
```

---

## Risk Posture Rating

The tool automatically assigns a risk rating based on the current compliance score.

| Score | Risk Posture |
|---|---|
| 80% and above | LOW RISK |
| 60% - 79% | MODERATE RISK |
| 40% - 59% | HIGH RISK |
| Below 40% | CRITICAL RISK |

The risk posture becomes meaningful once at least 70-80% of controls have been assessed.

---

## Compliance Score Formula

```
Score = (Compliant + Partial x 0.5) / Assessed Controls x 100
```

Controls marked as Not Applicable or Pending are excluded from the denominator.

---

## Report Output

Reports are saved as timestamped `.txt` files under the `reports/` directory. Each report includes:

- Organization name, auditor name, and assessment date
- Executive summary with overall compliance score and risk posture
- Full clause-by-clause and Annex A control breakdown with status per control
- Dedicated remediation section listing all Non-Compliant and Partial controls with audit notes

```
======================================================================
       ISO 27001:2022 COMPLIANCE ASSESSMENT REPORT
======================================================================
  Organization : Acme Corporation
  Auditor      : Md Rahat Rahman Akas
  Started      : 2026-03-01
  Generated    : 2026-03-04 14:32

  EXECUTIVE SUMMARY
----------------------------------------------------------------------
  Compliance Score     : 67.4%
  Risk Posture         : MODERATE RISK
  Assessment Progress  : 89.7%

  Compliant            : 62
  Partial              : 18
  Non-Compliant        : 24
  Not Applicable       : 8
  Pending              : 5
```

---

## ISO 27001:2022 Control Coverage

| Domain | Controls |
|---|---|
| Clause 4-10 (Mandatory Requirements) | 25 |
| A.5 Organizational Controls | 37 |
| A.6 People Controls | 8 |
| A.7 Physical Controls | 14 |
| A.8 Technological Controls | 34 |
| **Total** | **118** |

---

## Roadmap

- [ ] CSV export for integration with Excel and GRC platforms
- [ ] Risk register module
- [ ] Statement of Applicability (SoA) generator
- [ ] Multi-auditor support
- [ ] Web interface (Flask / FastAPI)

---

## Author

**Md Rahat Rahman Akas**
ISO 27001:2022 Lead Auditor | GRC & SOC Operations Specialist

- Email: farhanrahat51@gmail.com
- LinkedIn: [md-rahat-rahman-akas-3a51552aa](https://linkedin.com/in/md-rahat-rahman-akas-3a51552aa)
- Medium: [@mdrahatrahmanakas](https://medium.com/@mdrahatrahmanakas)

---

## License

MIT License — free to use, modify, and distribute with attribution.
See [LICENSE](./LICENSE) for full terms.
