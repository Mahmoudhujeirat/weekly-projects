from queue_service import Queue

q = Queue('jobs.db')
try:
    job = q.add('Generate invoice', now=0)
    for now in (0, 2, 6):
        claimed = q.claim(now)
        if claimed:
            print('Claimed:', claimed)
            print('Result:', q.finish(claimed[0], False, now))
finally:
    q.close()
