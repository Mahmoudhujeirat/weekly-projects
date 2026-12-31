import tempfile
import unittest
from pathlib import Path
from queue_service import Queue

class QueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name)/'test.db'
        self.q = Queue(self.path)
    def tearDown(self):
        self.q.close()
        self.tmp.cleanup()
    def test_success(self):
        i = self.q.add('invoice', 0)
        self.assertEqual(self.q.claim(0), (i,'invoice',1))
        self.assertEqual(self.q.finish(i,True,0),'done')
        self.assertIsNone(self.q.claim(100))
    def test_backoff_and_dead_letter(self):
        i = self.q.add('invoice',0)
        for n,t in enumerate((0,2,6),1):
            self.assertEqual(self.q.claim(t)[2],n)
            self.assertEqual(self.q.finish(i,False,t),'dead' if n==3 else 'pending')
            self.assertIsNone(self.q.claim(t+1))
        self.assertIsNone(self.q.claim(100))
    def test_no_double_claim(self):
        self.q.add('invoice',0)
        other = Queue(self.path)
        try:
            self.assertIsNotNone(self.q.claim(0))
            self.assertIsNone(other.claim(0))
        finally:
            other.close()
    def test_persistence(self):
        i = self.q.add('invoice',0)
        other = Queue(self.path)
        try:
            self.assertEqual(other.claim(0)[0],i)
        finally:
            other.close()
    def test_invalid_payload(self):
        with self.assertRaises(ValueError): self.q.add(' ')
    def test_invalid_transition(self):
        i = self.q.add('invoice',0)
        with self.assertRaises(ValueError): self.q.finish(i,True,0)
