import unittest
import pandas as pd
from reconcile import reconcile
from benchmark import scenario

class ExtendedTests(unittest.TestCase):
    def test_larger_scenario(self):
        b,l,expected=scenario(1000)
        r=reconcile(b,l)
        self.assertEqual(dict(zip(r.txn_id,r.status)),expected)
        self.assertEqual(r.difference_cents.sum(),b.cents.sum()-l.cents.sum())

    def test_null_id(self):
        b=pd.DataFrame({"txn_id":[None],"cents":[100]})
        with self.assertRaises(ValueError):
            reconcile(b,b)

    def test_fractional_amount(self):
        b=pd.DataFrame({"txn_id":["A"],"cents":[1.5]})
        with self.assertRaises(ValueError):
            reconcile(b,b)

    def test_negative_amount(self):
        b=pd.DataFrame({"txn_id":["A"],"cents":[-100]})
        self.assertEqual(reconcile(b,b).status.iloc[0],"matched")

    def test_duplicate_both_sides(self):
        b=pd.DataFrame({"txn_id":["A","A"],"cents":[100,200]})
        r=reconcile(b,b)
        self.assertEqual(r.status.iloc[0],"duplicate")
        self.assertEqual(r.difference_cents.iloc[0],0)

if __name__=="__main__":
    unittest.main()
