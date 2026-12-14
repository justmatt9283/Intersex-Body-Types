import unittest
from scripts.commit_ingestion import ingest

class IngestionTests(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.c, self.d = [x*64 for x in "abcd"]
        self.data = {self.a: [], self.b: [self.a], self.c: [self.a], self.d: [self.b,self.c]}
    def read(self, path):
        oid = path.rsplit("/",1)[-1]
        return {"sha":oid,"tree":{"sha":"e"*64},"parents":[{"sha":p} for p in self.data[oid]]}
    def test_merge_deduplication(self):
        rows = ingest("owner/repo",self.d,self.read)
        self.assertEqual(len(rows),4)
        self.assertEqual(rows[-1]["parent_oids"],[self.b,self.c])
    def test_repeatable_records(self):
        self.assertEqual(ingest("owner/repo",self.d,self.read),ingest("owner/repo",self.d,self.read))
    def test_missing_parent(self):
        del self.data[self.a]
        with self.assertRaises(KeyError): ingest("owner/repo",self.d,self.read)
    def test_mismatch(self):
        with self.assertRaises(ValueError):
            ingest("owner/repo",self.d,lambda _:self.read("/"+self.a))
    def test_invalid_head(self):
        with self.assertRaises(ValueError): ingest("owner/repo","main",self.read)
    def test_sha1(self):
        oid="a"*40
        self.assertEqual(len(ingest("owner/repo",oid,lambda _:{"sha":oid,"tree":{"sha":"b"*40},"parents":[]})),1)
