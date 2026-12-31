# Durable Retry Queue

A small Python/SQLite job queue demonstrating transactional job claims, persistent state, exponential retry delays and dead-letter handling. It simulates a worker rather than executing arbitrary payloads.

## Requirements
Python 3.10+; no external dependencies.

## Run
From the project directory:

```sh
python demo.py
python -m unittest discover -s tests -v
```

The demo creates `jobs.db` locally and simulates three failed attempts at times 0, 2 and 6. The third failure moves the job to the dead state. Delete the demo database between runs for a clean demonstration.

## Design
Jobs start pending. `claim` uses a SQLite immediate transaction to select and mark a ready job running. `finish` marks success as done, or schedules a retry after 2^attempts seconds. After three attempts a failed job becomes dead. All timestamps are Unix seconds; the demo and tests inject deterministic times.

## Limitations
This educational implementation has no crash recovery or lease expiry: a worker crash can leave a running job stranded. It has no network API, authentication, actual task execution, or exactly-once delivery guarantee. Use a separate connection per worker. Production systems need recovery, observability and idempotent handlers.

## Exercise
Implement expiring leases with unique claim tokens and test stale worker acknowledgements.
