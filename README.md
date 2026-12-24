# ReconcileIQ

[Live site](https://reconcileiq-amber.vercel.app/)

Financial data reconciliation and quality analytics — AI-assisted learning project, December 2026.

## Run locally
```bash
python -m pip install -r requirements.txt
python -m unittest discover -v
python reconcile.py
python benchmark.py --rows 10000
python advanced_report.py
```

Outputs include synthetic bank and ledger CSVs, reconciliation results, Excel exception reports and BI-ready CSV. All amounts are integer cents.

## Method
SQLite CTEs aggregate each source by transaction ID before joining, avoiding many-to-many row multiplication. UNION and LEFT JOIN retain unmatched IDs. CASE identifies duplicates, missing records, amount mismatches and matches. Duplicate status takes precedence.

## Validation
The small synthetic scenario expects 101 unique IDs and four deliberately injected exceptions. The larger benchmark verifies every label against synthetic ground truth and checks the balance invariant. GitHub Actions runs tests and report generation. Check the Actions results before citing measured metrics.

## Reporting and learning
- [Power BI report guide](docs/power-bi.md)
- [Interview preparation](docs/interview.md)
- [Project guide](PROJECT_GUIDE.md)

## Limitations
Synthetic data only, exact ID matching, single currency, no production banking integration. The Power BI guide is not a native PBIX report. Independently reproduce and explain the AI-assisted implementation before claiming technical proficiency.
