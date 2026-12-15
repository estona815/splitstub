"""Predeclared comparison. Same 3,000 deals as verify.py. Both true rules.
Round each exact monthly entitlement half up. Show every nonempty month mask.
Count unique wrong-rule matches vs neither, both and true-only. No exclusions.
Measure flag precision against an independent month-by-month balance ledger.
These synthetic cases are not estimates of artist outcomes."""
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import subprocess,json,sys
page=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').read_text()
engine=page.split('<script id="engine">')[1].split('</script>')[0]
cases=list(product([0,1,33,50,99,100],[0,1,100,300],product([0,1,99,100,101],repeat=3)))
js=engine+"""
const cases=JSON.parse(require('fs').readFileSync(0,'utf8'));
console.log(JSON.stringify(cases.map(x=>{const rows=simulate(...x);return [rows,typeof roundingConflict==='function'? [0,1].map(j=>Array.from({length:7},(_,k)=>{let paid=rows.map((r,i)=>(k+1)&(1<<i)?r.models[j].b:null);return roundingConflict(rows,paid,match(rows,paid).verdict)})):null]})));
"""
observed=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert len(observed)==len(cases)==3000
counts=dict(true_only=0,both=0,neither=0,wrong_only=0);example=None;flagged=0
for (share,cost,net),(rows,flags) in zip(cases,observed):
 monthly=[]
 for rule in (0,1):
  left=F(cost);series=[]
  for x in net:
   base=F(x*share,100) if rule else F(x)
   repay=min(base,left);left-=repay
   pay=(base-repay)*(1 if rule else F(share,100))
   series.append(int(pay+F(1,2)))
  monthly.append(series)
 cum=[[r['models'][j]['b'] for r in rows] for j in (0,1)]
 for j,mask in product((0,1),range(1,8)):
  def fits(a,b):return all(a[i]==b[i] for i in range(3) if mask&(1<<i))
  correct=fits(monthly[j],cum[j]);other=fits(monthly[j],cum[1-j])
  label=('both' if other else 'true_only') if correct else ('wrong_only' if other else 'neither')
  counts[label]+=1
  if label=='wrong_only' and share==50 and cost and min(net)>0 and (example is None or sum(net)>sum(example[2])):
   example=(share,cost,net,j,mask,monthly[j],cum)
  if flags is not None:
   needed=not fits(cum[j],cum[1-j]) and fits(cum[j],monthly[1-j])
   assert flags[j][mask-1] is needed
   flagged+=int(needed)
print(counts,example,'flags',flagged)
assert sum(counts.values())==42000

assert flagged==counts['wrong_only']==498
