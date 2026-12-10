#!/usr/bin/env python3
"""Regenerate the file:// fallback from the canonical standalone Studio."""
from pathlib import Path
import argparse, json, re
p=Path(__file__).resolve().parents[1]
index=p/'index.html'
studio=(p/'AcroGraph_Flyer_Studio_v013_preview.html').read_text(encoding='utf-8')
encoded=json.dumps(studio,ensure_ascii=False).replace('<',r'\u003c').replace('\u2028',r'\u2028').replace('\u2029',r'\u2029')
old=index.read_text(encoding='utf-8')
new,n=re.subn(r'^const STUDIO_HTML=.*?;$',lambda m:'const STUDIO_HTML='+encoded+';',old,flags=re.M)
if n!=1: raise SystemExit('Expected exactly one STUDIO_HTML declaration')
a=argparse.ArgumentParser()
a.add_argument('--check',action='store_true')
args=a.parse_args()
if args.check:
 if old!=new: raise SystemExit('Studio fallback out of sync')
 print('Studio fallback matches standalone')
else:
 index.write_text(new,encoding='utf-8')
 print('Studio fallback regenerated')
