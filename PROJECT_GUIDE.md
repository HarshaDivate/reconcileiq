# ReconcileIQ — starter implementation

AI-assisted learning project using synthetic transactions only. No real customer or banking data.

## Run
```sh
python -m pip install -r requirements.txt
python -m unittest -v
python reconcile.py
```

The program creates two source CSVs, a reconciliation CSV and an Excel workbook in output/. SQL aggregates transaction IDs before matching to avoid many-to-many joins. Duplicate IDs take precedence over other exception types; investigate them manually. Amounts are integer cents to avoid floating-point arithmetic.

## Learning exercises
Explain the CTEs, UNION, LEFT JOIN, COALESCE and CASE. Recreate the summary using Excel pivot tables and COUNTIF. Add date and currency validation, then test nulls, negative amounts and multiple exceptions. Record actual test output before citing metrics on a resume.

This starter matches exact transaction IDs only. It does not implement fuzzy matching, production controls or a Power BI dashboard. The sample is deterministic, not a real-world benchmark.
