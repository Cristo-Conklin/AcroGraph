#!/usr/bin/env python3
"""Deterministic contribution intake. Never publishes or modifies an input database."""
import argparse, copy, hashlib, json, re
from pathlib import Path

SCHEMA='acrograph.contribution.v0.1'
BATCH='acrograph.contribution.batch.v0.2'
LEDGER='contributionReviewV1'
OPS={'add_variant','add_machine','correct_notation','add_reference'}
ROLES={'creator','notator','performer','media_author','reviewer','contributor'}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def canonical(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def unique_object(items):
    d={}
    for k,v in items:
        require(k not in d,'Duplicate JSON key: '+k); d[k]=v
    return d
def loads(s): return json.loads(s,object_pairs_hook=unique_object,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('Invalid JSON constant '+x)))
def read_db(p):
    b=Path(p).read_bytes(); d=loads(b.decode('utf-8')); index(d); return d,sha(b)
def index(d):
    require(isinstance(d,dict) and isinstance(d.get('machines'),list),'Expected database machines[]')
    out={}
    for m in d['machines']:
        require(isinstance(m,dict) and isinstance(m.get('id'),str) and isinstance(m.get('name'),str),'Invalid machine')
        require(m['id'] not in out,'Duplicate machine ID'); out[m['id']]=m
    return out
def string(x,n,needed=False): return isinstance(x,str) and len(x)<=n and (not needed or bool(x.strip()))
def routes(a):
    return [{k:str(r.get(k) or '') for k in ('label','raw','rotationFrame','status')} for r in a] if isinstance(a,list) else []
def snapshot(m):
    return {'id':m['id'],'name':m['name'],'raw':m.get('raw') or '', 'routes':routes((m.get('researchWIP') or {}).get('routes')), 'alternatives':routes((m.get('notationReviewWIP') or {}).get('alternatives'))}
def validate(p):
    require(isinstance(p,dict) and p.get('schema')==SCHEMA,'Unsupported proposal')
    require(p.get('operation') in OPS and string(p.get('contributor'),120,True),'Invalid operation/contributor')
    require(isinstance(p.get('baseline_sha256'),str) and re.fullmatch('[a-f0-9]{64}',p['baseline_sha256']),'Invalid baseline hash')
    t=p.get('target'); c=p.get('change'); credits=p.get('credits')
    require(isinstance(t,dict) and string(t.get('name'),180,True) and isinstance(c,dict),'Invalid target/change')
    require(string(c.get('notation'),20000) and string(c.get('notes'),20000) and c.get('variant_type') in {'unresolved','notation','execution'},'Invalid notation/notes/type')
    refs=c.get('references'); require(isinstance(refs,list) and len(refs)<=30 and all(string(r,2000) and re.fullmatch(r'https?://[^\s]+',r,re.I) for r in refs),'Invalid references')
    require(bool(refs) if p['operation']=='add_reference' else bool(c['notation'].strip()),'Missing reference or notation')
    require(isinstance(credits,list) and len(credits)<=50,'Invalid credits')
    for cr in credits:
        require(isinstance(cr,dict) and string(cr.get('name'),120,True) and isinstance(cr.get('roles'),list) and cr['roles'] and all(isinstance(r,str) and r in ROLES for r in cr['roles']),'Invalid credit')
    if p['operation']=='add_machine': require(t.get('id') is None and p.get('base') is None,'New machine must not have ID/base')
    else: require(isinstance(t.get('id'),str) and isinstance(p.get('base'),dict),'Existing machine needs base')
    return p
def parse(text):
    require(len(text)<=10_000_000,'Input too large')
    # The generated JSON is last. Never trust prose outside it.
    if not text.lstrip().startswith('{'):
        blocks=re.findall(r'^```json\s*\n(.*?)\n```[ \t]*$',text,re.M|re.S|re.I); require(blocks,'No JSON block'); text=blocks[-1]
    p=loads(text)
    if isinstance(p,dict) and p.get('schema')==BATCH:
        entries=p.get('entries'); require(isinstance(entries,list) and 1<=len(entries)<=200,'Invalid batch size')
        for e in entries:
            validate(e); require(e['contributor']==p.get('contributor') and e['baseline_sha256']==p.get('baseline_sha256'),'Mixed profile/baseline')
        return entries
    return [validate(p)]
def names(m): return {str(n).strip().casefold() for n in [m['name'],*(m.get('aliases') or [])]}
def review(current,current_sha,base,base_sha,entries):
    ci=index(current); bi=index(base); existing=current.get(LEDGER,[])
    require(isinstance(existing,list) and all(isinstance(e,dict) and isinstance(e.get('id'),str) for e in existing),'Malformed review ledger')
    ids={e['id'] for e in existing}; seen=set(); result=[]
    for p in entries:
        pid=sha(canonical(p)); t=p['target']; c=p['change']; m=ci.get(t['id']); b=bi.get(t['id']); problems=[]; warnings=[]
        if p['baseline_sha256']!=base_sha: problems.append('Original baseline SHA-256 mismatch')
        if pid in seen: problems.append('Repeated identical proposal in batch')
        seen.add(pid)
        if p['operation']=='add_machine':
            if any(t['name'].strip().casefold() in names(x) for x in [*ci.values(),*bi.values()]): problems.append('Existing machine name/alias; use existing target')
        else:
            if b is None or m is None: problems.append('Target missing in original or current database')
            else:
                if p['base']!=snapshot(b) or t['name']!=b['name']: problems.append('Submitted baseline fields do not match verified original')
                if b!=m: problems.append('Full target record changed; rebase/review manually')
                if c['notation'] and c['notation'] in [m.get('raw'),*[r['raw'] for r in routes((m.get('researchWIP') or {}).get('routes'))],*[r['raw'] for r in routes((m.get('notationReviewWIP') or {}).get('alternatives'))]]: warnings.append('Notation already present; may be additional attribution, not a new path')
        status='ALREADY_ACCEPTED' if pid in ids else ('CONFLICT' if problems else 'REVIEWABLE')
        result.append({'id':pid,'status':status,'target':t,'operation':p['operation'],'problems':problems,'warnings':warnings,'proposed':c,'credits':p['credits']})
    report={'schema':'acrograph.intake.review.v1','current_sha256':current_sha,'baseline_sha256':base_sha,'entries':result}
    report['review_sha256']=sha(canonical(report)); return report
def merge(current,report,entries,selected,review_sha,reviewer):
    require(report['review_sha256']==review_sha,'Review digest mismatch; review again')
    require(string(reviewer,120,True),'Reviewer required (self-declared)')
    require(selected and len(selected)==len(set(selected)),'Select unique reviewed IDs')
    allowed={r['id'] for r in report['entries'] if r['status']=='REVIEWABLE'}
    require(set(selected)<=allowed,'Selected entry is conflicting, unknown or already accepted')
    byid={sha(canonical(p)):p for p in entries}; out=copy.deepcopy(current); ledger=out.setdefault(LEDGER,[])
    for pid in sorted(selected):
        ledger.append({'id':pid,'status':'accepted_for_semantic_review','reviewer':reviewer,'review_sha256':review_sha,'proposal':copy.deepcopy(byid[pid])})
    receipt={'schema':'acrograph.intake.receipt.v1','review_sha256':review_sha,'accepted':sorted(selected),'current_sha256':report['current_sha256'],'staged_canonical_sha256':sha(canonical(out)),'active_routes_changed':False}
    return out,receipt
def write_new(p,obj):
    with Path(p).open('x',encoding='utf-8') as f: json.dump(obj,f,ensure_ascii=False,indent=2,allow_nan=False); f.write('\n')
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--current',required=True);ap.add_argument('--baseline',help='Exact original database; defaults to current');ap.add_argument('--proposal',required=True);ap.add_argument('--accept',nargs='+');ap.add_argument('--review-sha');ap.add_argument('--reviewer');ap.add_argument('--out-dir',type=Path);a=ap.parse_args()
    try:
        current,cs=read_db(a.current);base,bs=read_db(a.baseline or a.current);entries=parse(Path(a.proposal).read_text());r=review(current,cs,base,bs,entries)
        if not a.accept: print(json.dumps(r,ensure_ascii=False,indent=2)); return
        require(a.out_dir is not None,'--out-dir required with --accept'); out,receipt=merge(current,r,entries,a.accept,a.review_sha,a.reviewer)
        a.out_dir.mkdir(parents=True,exist_ok=False)
        write_new(a.out_dir/'staging_database.json',out);write_new(a.out_dir/'receipt.json',receipt);write_new(a.out_dir/'review.json',r); print('Staging intake only; no active route changes. '+str(a.out_dir))
    except (ValueError,TypeError,KeyError,OSError) as e: ap.exit(1,f'ERROR: {e}\n')
if __name__=='__main__':main()
