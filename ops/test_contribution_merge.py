import copy, json, unittest
from pathlib import Path
from contribution_merge import *
class IntakeTest(unittest.TestCase):
    def setUp(self):
        self.db,self.h=read_db(Path(__file__).resolve().parents[1]/'database.json')
        self.m=index(self.db)['site_machine_attitude']
        self.p={'schema':SCHEMA,'operation':'add_variant','contributor':'Test contributor','baseline_sha256':self.h,'target':{'id':self.m['id'],'name':self.m['name']},'base':snapshot(self.m),'change':{'notation':'Bird [X/4] TEST_UNRESOLVED','variant_type':'unresolved','references':['https://example.org/test'],'notes':'Test only'},'credits':[{'name':'Test performer','roles':['performer']}]}
    def run_review(self,db=None,ps=None):
        return review(self.db if db is None else db,self.h,self.db,self.h,[self.p] if ps is None else ps)
    def test_roundtrip(self):
        b={'schema':BATCH,'contributor':self.p['contributor'],'baseline_sha256':self.h,'entries':[self.p]}; self.assertEqual(parse('Text\n```json\n'+json.dumps(b)+'\n```'),[self.p])
    def test_merge_preserves_all_original_fields(self):
        r=self.run_review(); pid=r['entries'][0]['id']; self.assertEqual(r['entries'][0]['status'],'REVIEWABLE')
        out,rec=merge(self.db,r,[self.p],[pid],r['review_sha256'],'Reviewer');self.assertFalse(rec['active_routes_changed']); self.assertEqual(out.pop(LEDGER)[0]['proposal'],self.p);self.assertEqual(out,self.db)
    def test_full_record_conflict(self):
        d=copy.deepcopy(self.db);index(d)[self.m['id']]['sourceUrl']='https://example.org/changed'; self.assertEqual(self.run_review(d)['entries'][0]['status'],'CONFLICT')
    def test_unrelated_change(self):
        d=copy.deepcopy(self.db);next(m for m in d['machines'] if m['id']!=self.m['id'])['notes']='unrelated'; self.assertEqual(self.run_review(d)['entries'][0]['status'],'REVIEWABLE')
    def test_forged_base(self):
        p=copy.deepcopy(self.p);p['base']['raw']='wrong';self.assertEqual(self.run_review(ps=[p])['entries'][0]['status'],'CONFLICT')
    def test_wrong_hash(self):
        p=copy.deepcopy(self.p);p['baseline_sha256']='0'*64;self.assertEqual(self.run_review(ps=[p])['entries'][0]['status'],'CONFLICT')
    def test_stale_review(self):
        r=self.run_review();self.assertRaises(ValueError,merge,self.db,r,[self.p],[r['entries'][0]['id']],'bad','reviewer')
    def test_duplicate_and_replay(self):
        r=self.run_review(ps=[self.p,self.p]);self.assertEqual(r['entries'][1]['status'],'CONFLICT');r=self.run_review();o,_=merge(self.db,r,[self.p],[r['entries'][0]['id']],r['review_sha256'],'reviewer');self.assertEqual(self.run_review(o)['entries'][0]['status'],'ALREADY_ACCEPTED')
    def test_batch_same_target_preserved(self):
        p=copy.deepcopy(self.p);p['change']['notation']='Second test';r=self.run_review(ps=[self.p,p]);ids=[e['id'] for e in r['entries']];a,_=merge(self.db,r,[self.p,p],ids,r['review_sha256'],'r');b,_=merge(self.db,r,[self.p,p],ids[::-1],r['review_sha256'],'r');self.assertEqual(a,b);self.assertEqual(len(a[LEDGER]),2)
    def test_new_machine_conflict(self):
        p=copy.deepcopy(self.p);p.update(operation='add_machine',target={'id':None,'name':'Attitude'},base=None);self.assertEqual(self.run_review(ps=[p])['entries'][0]['status'],'CONFLICT')
    def test_no_invalid_urls(self):
        p=copy.deepcopy(self.p);p['change']['references']=['javascript:alert(1)'];self.assertRaises(ValueError,parse,json.dumps(p))
if __name__=='__main__':unittest.main()
