import unittest
from reconcile import sample, reconcile

class ReconciliationTest(unittest.TestCase):
    def test_sample(self):
        bank, ledger = sample()
        result = reconcile(bank, ledger)
        self.assertEqual(result.status.value_counts().to_dict(), {
            'matched': 97, 'duplicate': 1, 'missing_bank': 1,
            'missing_ledger': 1, 'amount_mismatch': 1})
        self.assertEqual(result.difference_cents.sum(), bank.cents.sum()-ledger.cents.sum())

if __name__ == '__main__':
    unittest.main()
