# Responsible AI Programme Governance and Control Tracker

> Synthetic learning project built Dec 2026 for internship preparation. All data is synthetic and generated for demonstration; no employer or customer data is used.

Tracks responsible AI controls across a programme portfolio, including evidence, owners and due dates, and scores residual governance risk when reviews fall overdue.

## Architecture

```mermaid
flowchart LR
    Control register --> Evidence check --> Due date scan --> Risk scoring --> Owner alerts --> Audit pack
```

## What it demonstrates

- Clear input validation and documented scoring or routing rules
- Human review gates where automated decisions carry risk
- Auditable outputs with owners, reasons and measurable outcomes
- Standard library only Python, so the demo runs anywhere

## Run

```bash
python3 main.py
python3 -m unittest -q
```

## Limitations

Synthetic demo data only. Thresholds in `config.json` are illustrative and would be calibrated with stakeholders, real volumes and governance owners before any production use.
