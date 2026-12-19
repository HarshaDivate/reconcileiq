# Power BI report build guide

Run python reconcile.py and import output/reconciliation.csv into Power BI Desktop as Results. Set transaction ID and status to text, counts and cents to whole numbers. Keep missing source values null.

Create measures:
```dax
Transaction IDs = COUNTROWS(Results)
Matched IDs = CALCULATE([Transaction IDs], Results[status] = "matched")
Exceptions = [Transaction IDs] - [Matched IDs]
Match Rate = DIVIDE([Matched IDs], [Transaction IDs])
Net Difference = DIVIDE(SUM(Results[difference_cents]), 100)
Absolute Difference = DIVIDE(SUMX(Results, ABS(Results[difference_cents])), 100)
```

Use KPI cards for IDs, exceptions and match rate; a bar chart by status; and an exception detail table with ID, source counts, source amounts and difference. Filter out matched records in the detail table. Format rate as percentage. Net difference can hide offsetting errors; show absolute difference too.

Validation: compare each measure with the CSV and Excel summary. This is a report specification, not a completed PBIX file. Use synthetic data only.
