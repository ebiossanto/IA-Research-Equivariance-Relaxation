from model import *
from fractions import Fraction
from pathlib import Path
import json
out=[]
# Deterministic glued competitors on Q4.
for region in range(4):
  others=[i for i in range(4) if i!=region]
  for a in range(len(others)+1):
    for b in range(len(others)+1):
      L=tuple(others[:a]); R=tuple(others[-b:] if b else ())
      lab=glued_quotient(4,region,L,R); k=len(set(lab))
      if k<=8:
        c=evaluate(4,lab,linear_partial_refinements(4,k)); d=c.to_json(); d.update(kind='glued',region=region,left=L,right=R); out.append(d)
# Stochastic adversarial searches away from partial refinements.
for k in [5,6,7,8]:
  for seed in range(2):
    b,_=stochastic_search(4,k,steps=250,seed=seed,min_distance=Fraction(1,10))
    if b:
      d=b.to_json(); d.update(kind='stochastic',seed=seed,k=k); out.append(d)
from pathlib import Path
_OUT = Path(__file__).resolve().parent.parent / 'results' / 'candidates_reproduced.json'
_OUT.parent.mkdir(parents=True, exist_ok=True)
Path(_OUT).write_text(json.dumps(out, indent=2))
print('wrote', _OUT)
print('candidates', len(out))
# Pareto-like summary
rows=sorted(out,key=lambda d:(float(Fraction(d['trans_max'])),float(Fraction(d['error']))))
for d in rows[:15]: print(d['kind'],d.get('k',d['classes']),d['error'],d['trans_max'],d['inv_max'],d['comm_max'],d['distance_partial'])
