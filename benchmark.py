"""Deterministic larger synthetic scenario with known exception labels."""
import argparse
from time import perf_counter
import pandas as pd
from reconcile import reconcile

def scenario(n=10000):
    if n < 100:
        raise ValueError("Use at least 100 transactions")
    ledger = pd.DataFrame({"txn_id":[f"T{i:08}" for i in range(n)], "cents":[100+i*17 for i in range(n)]})
    bank = ledger.copy()
    k = n//100
    bank.loc[:k-1,"cents"] += 250
    bank = bank.drop(index=range(k,2*k))
    bank = pd.concat([bank,bank.loc[2*k:3*k-1],pd.DataFrame({"txn_id":[f"X{i:08}" for i in range(k)],"cents":[500]*k})],ignore_index=True)
    expected = {f"T{i:08}": ("amount_mismatch" if i<k else "missing_bank" if i<2*k else "duplicate" if i<3*k else "matched") for i in range(n)}
    expected.update({f"X{i:08}":"missing_ledger" for i in range(k)})
    return bank,ledger,expected

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--rows",type=int,default=10000)
    args=parser.parse_args()
    bank,ledger,expected=scenario(args.rows)
    start=perf_counter()
    result=reconcile(bank,ledger)
    elapsed=perf_counter()-start
    actual=dict(zip(result.txn_id,result.status))
    assert actual==expected, "Classification differs from synthetic ground truth"
    assert result.difference_cents.sum()==bank.cents.sum()-ledger.cents.sum()
    print(result.status.value_counts().to_string())
    print(f"Source rows: {len(bank)+len(ledger)}; unique IDs: {len(result)}; elapsed seconds: {elapsed:.4f}")
    print("All synthetic labels and balance invariant verified")

if __name__=="__main__":
    main()
