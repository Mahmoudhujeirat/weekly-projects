# API Health Monitor

A dependency-free Python CLI that checks HTTP endpoints concurrently, records response status and latency, and exports a timestamped JSON report.

## Requirements
Python 3.9+ and internet access for real endpoint checks.

## Quick start
Edit `endpoints.json` to contain the HTTP(S) URLs you want to monitor.

```bash
python monitor.py
python monitor.py --config endpoints.json --output report.json --timeout 5
python -m unittest discover -s tests -v
```

Exit code 0 means every endpoint returned a 2xx status; 1 means at least one check failed; 2 indicates invalid arguments or configuration. Latency measures time to response headers, not full download time. Redirects are followed by Python's HTTP client. The timeout applies to socket operations, not a strict total request deadline.

## Architecture
- `check`: checks one endpoint and handles HTTP/network failures.
- `run`: uses a thread pool of up to five workers.
- `main`: validates configuration, prints results and writes JSON.
- `tests/`: mocked network tests; no internet required.

## Next steps
Add SQLite history, retry/backoff, and a React dashboard. This version performs a single batch per invocation; it does not run continuously. Only monitor endpoints you are authorized to access.
