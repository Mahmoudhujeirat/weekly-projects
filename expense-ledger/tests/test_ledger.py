import sqlite3
import unittest
from ledger import initialize, add, summary, cents, euros

class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        initialize(self.db)
        self.addCleanup(self.db.close)

    def test_exact_money(self):
        self.assertEqual(cents('0.10') + cents('0.20'), 30)
        self.assertEqual(euros(30), '0.30 EUR')

    def test_invalid_money(self):
        for value in ('NaN', 'Infinity', '-1', '0', '1.001', 'abc'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                cents(value)

    def test_grouping_and_month(self):
        add(self.db, '2026-12-01', 'Food', '2.50')
        add(self.db, '2026-12-02', ' food ', '1.20')
        add(self.db, '2026-11-30', 'food', '99')
        add(self.db, '2026-12-03', 'travel', '5')
        self.assertEqual(summary(self.db, '2026-12'), [('travel', 500), ('food', 370)])

    def test_empty_month(self):
        self.assertEqual(summary(self.db, '2026-12'), [])

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            add(self.db, '2026-02-30', 'food', '1')

    def test_invalid_month(self):
        with self.assertRaises(ValueError):
            summary(self.db, '2026-13')

    def test_parameterized_sql(self):
        category = "x'); DROP TABLE expenses;--"
        add(self.db, '2026-12-01', category, '1')
        self.assertEqual(summary(self.db, '2026-12'), [(category.lower(), 100)])

    def test_empty_category(self):
        with self.assertRaises(ValueError):
            add(self.db, '2026-12-01', ' ', '1')
