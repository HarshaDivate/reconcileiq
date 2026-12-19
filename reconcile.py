"""Reproducible reconciliation demo. All amounts are integer cents."""
from pathlib import Path
import sqlite3
import pandas as pd

SQL = """
WITH b AS (SELECT txn_id, COUNT(*) n, SUM(cents) amount FROM bank GROUP BY txn_id),
l AS (SELECT txn_id, COUNT(*) n, SUM(cents) amount FROM ledger GROUP BY txn_id),
ids AS (SELECT txn_id FROM b UNION SELECT txn_id FROM l)
SELECT ids.txn_id, b.n bank_count, l.n ledger_count,
 b.amount bank_cents, l.amount ledger_cents,
 COALESCE(b.amount,0)-COALESCE(l.amount,0) difference_cents,
 CASE WHEN b.n>1 OR l.n>1 THEN 'duplicate'
 WHEN b.n IS NULL THEN 'missing_bank'
 WHEN l.n IS NULL THEN 'missing_ledger'
 WHEN b.amount<>l.amount THEN 'amount_mismatch'
 ELSE 'matched' END status
FROM ids LEFT JOIN b USING(txn_id) LEFT JOIN l USING(txn_id)
ORDER BY ids.txn_id
"""

def reconcile(bank, ledger):
    for frame in (bank, ledger):
        if frame[['txn_id','cents']].isna().any().any():
            raise ValueError('Null transaction ID or amount')
        if not pd.api.types.is_integer_dtype(frame.cents):
            raise ValueError('Amounts must be integer cents')
    with sqlite3.connect(':memory:') as db:
        bank.to_sql('bank', db, index=False)
        ledger.to_sql('ledger', db, index=False)
        return pd.read_sql_query(SQL, db)

def sample():
    ledger = pd.DataFrame({'txn_id': [f'T{i:04}' for i in range(1,101)], 'cents': [i*137 for i in range(1,101)]})
    bank = ledger.copy()
    bank.loc[0,'cents'] += 500
    bank = bank.drop(index=1)
    bank = pd.concat([bank, bank.iloc[[2]], pd.DataFrame({'txn_id':['T0101'],'cents':[900]})], ignore_index=True)
    return bank, ledger

def main():
    bank, ledger = sample()
    result = reconcile(bank, ledger)
    out = Path('output')
    out.mkdir(exist_ok=True)
    bank.to_csv(out/'bank.csv', index=False)
    ledger.to_csv(out/'ledger.csv', index=False)
    result.to_csv(out/'reconciliation.csv', index=False)
    summary = result.status.value_counts().rename_axis('status').reset_index(name='count')
    with pd.ExcelWriter(out/'reconciliation.xlsx', engine='openpyxl') as writer:
        for name, frame in [('Bank',bank),('Ledger',ledger),('Results',result),('Summary',summary)]:
            frame.to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            ws.freeze_panes = 'A2'
            ws.auto_filter.ref = ws.dimensions
        ws = writer.sheets['Summary']
        ws['D1'] = 'Match rate'
        ws['D2'] = '=COUNTIF(Results!G:G,"matched")/COUNTA(Results!A2:A1048576)'
        ws['D2'].number_format = '0.0%'
    print(summary.to_string(index=False))

if __name__ == '__main__':
    main()
