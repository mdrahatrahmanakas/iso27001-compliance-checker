# 🔐 ISO 27001:2022 Compliance Checker

> A Python CLI tool for conducting ISO 27001:2022 gap assessments — covering all **93 Annex A controls** and **7 mandatory clauses** (Clauses 4–10).

Built by **Md Rahat Rahman Akas** — ISO 27001:2022 Lead Auditor | GRC & SOC Operations Specialist

---

## ✨ Features

| Feature | Description |
|---|---|
| 📋 Full Control Coverage | All 93 Annex A controls + Clauses 4–10 (25 requirements) |
| 🎯 Status Tracking | Mark each control as Compliant, Partial, Non-Compliant, or N/A |
| 📊 Live Scoring | Real-time compliance score with visual progress bar |
| 💾 Persistent State | Progress auto-saved to JSON — resume anytime |
| 📝 Notes per Control | Add audit notes for each assessed control |
| 📄 Report Export | Generate a structured text report for stakeholders |
| 🔍 Filtered Review | Filter view by status (e.g. only Non-Compliant controls) |
| 🚫 Zero Dependencies | Runs on Python 3.10+ with stdlib only |

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/mdrahatrahmanakas/iso27001-compliance-checker.git
cd iso27001-compliance-checker

# Run the tool
python main.py
```

**Requirements:** Python 3.10 or higher. No pip installs needed.

---

## 🗂️ Project Structure

```
iso27001-compliance-checker/
├── main.py                  # CLI entry point & menu system
├── checker.py               # Core logic: state, scoring, status
├── report_generator.py      # Text report generation
├── requirements.txt         # No external deps — stdlib only
├── data/
│   ├── __init__.py
│   ├── controls.py          # All ISO 27001:2022 clauses & Annex A controls
│   └── compliance_state.json  # Auto-generated: your saved progress
└── reports/
    └── iso27001_report_*.txt  # Auto-generated: exported reports
```

---

## 📸 Screenshots

### Main Dashboard
```
╔══════════════════════════════════════════════════════════════════╗
║         ISO 27001:2022  COMPLIANCE CHECKER  v1.0               ║
║         Md Rahat Rahman Akas · Lead Auditor · GRC & SOC        ║
╚══════════════════════════════════════════════════════════════════╝

  Compliance Score  : ████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░  31.2%
  Assessment Cover  : 45.2% complete  (53/117 controls)

  ✅ Compliant 22   ⚠️  Partial 9   ❌ Non-Compliant 14   ➖ N/A 8   🔵 Pending 64
```

### Assessment View
```
  Control 3/8 · Clause 6: Planning
  ────────────────────────────────────────────────────────────

  6.1.3  Information security risk treatment
  Define and apply a risk treatment process; produce Statement of Applicability.

  Current status: PENDING

  ────────────────────────
    1. ✅ Compliant
    2. ⚠️  Partial
    3. ❌ Non-Compliant
    4. ➖ N/A
    s. Skip    b. Back    q. Quit to menu
```

---

## 📊 Compliance Score Formula

```
Score = (Compliant + Partial × 0.5) ÷ Assessed Controls × 100
```

N/A and Pending controls are excluded from the denominator.

---

## 📄 Report Output Example

```
======================================================================
       ISO 27001:2022 COMPLIANCE ASSESSMENT REPORT
======================================================================
  Organization : Acme Corporation
  Auditor      : Md Rahat Rahman Akas
  Started      : 2025-03-01
  Generated    : 2025-03-04 14:32

  EXECUTIVE SUMMARY
----------------------------------------------------------------------
  Compliance Score     : 67.4%
  Assessment Progress  : 89.7%

  ✅ Compliant         : 62
  ⚠️  Partial           : 18
  ❌ Non-Compliant     : 24
  ➖ Not Applicable    : 8
  🔵 Pending           : 5
```

---

## 🛡️ ISO 27001:2022 Coverage

| Domain | Controls |
|---|---|
| Clause 4–10 (Mandatory) | 25 requirements |
| A.5 Organizational Controls | 37 controls |
| A.6 People Controls | 8 controls |
| A.7 Physical Controls | 14 controls |
| A.8 Technological Controls | 34 controls |
| **Total** | **118 items** |

---

## 🔮 Roadmap

- [ ] CSV export for Excel/GRC platforms
- [ ] Risk register integration
- [ ] Statement of Applicability (SoA) generator
- [ ] Multi-auditor support
- [ ] Web UI (Flask/FastAPI)

---

## 👤 Author

**Md Rahat Rahman Akas**
- ISO 27001:2022 Lead Auditor
- GRC & SOC Operations Specialist
- 📧 farhanrahat51@gmail.com
- 💼 [LinkedIn](https://linkedin.com/in/md-rahat-rahman-akas-3a51552aa)
- 🌐 [Medium](https://medium.com/@mdrahatrahmanakas)

---

## 📜 License

MIT License — free to use, modify, and distribute with attribution.

---

> *"Security compliance isn't a destination — it's a continuous journey."*
