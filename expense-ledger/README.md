# Expense Ledger CLI

A local Python and SQLite application for recording expenses and generating monthly category totals. No third-party dependencies or network access required.

## Quick start
Requires Python 3.9 or newer. From the project directory:

```sh
python ledger.py add 12.50 food --day 2026-12-17
python ledger.py add 3.20 transport --day 2026-12-17
python ledger.py summary 2026-12
python -m unittest discover -s tests -v
```

Use `python3` if your system does not provide `python`. The expected total is 15.70 EUR on a fresh database. Use `--db demo.db` before the subcommand to choose a separate database. Dates use YYYY-MM-DD and amounts use a decimal point. The default date is today.

## Design
- SQLite stores expenses persistently with a primary key and a positive-amount constraint.
- Decimal validates monetary input; integer cents avoid floating-point rounding errors.
- Parameterized SQL protects queries from SQL injection through user input.
- GROUP BY and SUM calculate monthly totals by normalized category.
- Tests use isolated in-memory databases.

## Limitations
EUR only; no edit/delete, income, authentication, or encryption. Local database files are ignored by Git. This is a learning project, not accounting software.

## Practice extensions
Add CSV export, a delete command with confirmation, and an indexed date-range query. Then expose the ledger through a REST API.
