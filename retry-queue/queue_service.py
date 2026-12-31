import sqlite3
import time

class Queue:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, payload TEXT NOT NULL, state TEXT NOT NULL DEFAULT "pending", attempts INTEGER NOT NULL DEFAULT 0, ready REAL NOT NULL)')
        self.db.commit()

    def add(self, payload, now=None):
        if not isinstance(payload, str) or not payload.strip():
            raise ValueError('Payload must be nonempty text')
        with self.db:
            return self.db.execute('INSERT INTO jobs(payload,ready) VALUES (?,?)', (payload, time.time() if now is None else now)).lastrowid

    def claim(self, now=None):
        now = time.time() if now is None else now
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            row = self.db.execute("SELECT id,payload,attempts FROM jobs WHERE state='pending' AND ready<=? ORDER BY ready,id LIMIT 1", (now,)).fetchone()
            if row:
                self.db.execute("UPDATE jobs SET state='running',attempts=attempts+1 WHERE id=?", (row[0],))
                return row[0], row[1], row[2]+1

    def finish(self, job_id, success, now=None):
        now = time.time() if now is None else now
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            row = self.db.execute("SELECT attempts FROM jobs WHERE id=? AND state='running'", (job_id,)).fetchone()
            if not row:
                raise ValueError('Job is not running')
            attempts = row[0]
            state = 'done' if success else ('dead' if attempts>=3 else 'pending')
            self.db.execute('UPDATE jobs SET state=?,ready=? WHERE id=?', (state, now+2**attempts, job_id))
            return state

    def close(self):
        self.db.close()
