import argparse
import sqlite3
from decimal import Decimal, InvalidOperation
from datetime import date
from contextlib import closing


def cents(value):
    try:
        amount = Decimal(value)
        if not amount.is_finite() or not 0 < amount <= Decimal('1000000') or amount != amount.quantize(Decimal('.01')):
            raise ValueError('Enter a positive amount with at most two decimal places')
        return int(amount * 100)
    except InvalidOperation as exc:
        raise ValueError('Invalid amount') from exc


def initialize(db):
    db.execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, day TEXT NOT NULL, category TEXT NOT NULL, cents INTEGER NOT NULL CHECK(cents > 0))')


def add(db, day, category, amount):
    day = date.fromisoformat(day).isoformat()
    category = category.strip().lower()
    if not category:
        raise ValueError('Category cannot be empty')
    with db:
        db.execute('INSERT INTO expenses(day, category, cents) VALUES (?, ?, ?)', (day, category, cents(amount)))


def summary(db, month):
    if len(month) != 7 or date.fromisoformat(month + '-01').isoformat()[:7] != month:
        raise ValueError('Use YYYY-MM')
    return db.execute('SELECT category, SUM(cents) FROM expenses WHERE substr(day,1,7)=? GROUP BY category ORDER BY SUM(cents) DESC, category', (month,)).fetchall()


def euros(n):
    return f'{n // 100}.{n % 100:02d} EUR'


def main():
    parser = argparse.ArgumentParser(description='Local expense ledger')
    parser.add_argument('--db', default='expenses.db')
    commands = parser.add_subparsers(dest='command', required=True)
    entry = commands.add_parser('add')
    entry.add_argument('amount')
    entry.add_argument('category')
    entry.add_argument('--day', default=date.today().isoformat())
    report = commands.add_parser('summary')
    report.add_argument('month')
    args = parser.parse_args()
    try:
        with closing(sqlite3.connect(args.db)) as db:
            initialize(db)
            if args.command == 'add':
                add(db, args.day, args.category, args.amount)
                print('Expense saved')
            else:
                rows = summary(db, args.month)
                for category, total in rows:
                    print(f'{category}: {euros(total)}')
                print(f'Total: {euros(sum(total for _, total in rows))}')
    except (ValueError, sqlite3.Error) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
