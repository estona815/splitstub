from fractions import Fraction as F
from itertools import product
from pathlib import Path
from subprocess import check_output
import json
html=Path('index.html').read_text()
engine=html.split('<script id="engine">')[1].split('</script>')[0]
js=engine+"""
const rows=JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>simulate(...x));
let rejected=0;
for(const args of [[-1,0,[0,0,0]],[101,0,[0,0,0]],[1,0,[1,2]],[2,2,[1,-1,1]],[1,0,[0.1,0,1]],[5,1e8,[0,0,0]]]){
 try{simulate(...args)}catch(e){if(e instanceof RangeError)rejected++}
}
if(rejected!==6)throw Error('invalid inputs');
console.log(JSON.stringify(rows));
"""
cases=list(product([0,1,33,50,99,100],[0,1,100,300],product([0,1,99,100,101],repeat=3)))
assert len(cases)==3000
cases.extend([(50,10000,[8000,6000,10000]),(99,99999999,[99999999]*3)])
raw=check_output(['node','-e',js],input=json.dumps(cases).encode())
seen=json.loads(raw)
assert len(seen)==len(cases)
# Independent forward ledger. Service each outstanding balance from each new receipt.
def rnd(x):return int(x+F(1,2))
for (share,cost,net),rows in zip(cases,seen):
 assert len(rows)==3
 for j in range(2):
  left=F(cost);paid=F(0);income=0
  for cash,r in zip(net,rows):
   income+=cash
   pot=F(cash) if j==0 else F(cash*share,100)
   take=min(pot,left);left-=take
   before=rnd(paid)
   paid+=(pot-take)*(F(share,100) if j==0 else 1)
   delta=rnd(paid)-before
   assert r['gross']==income and 0<=delta<=cash
   assert r['models'][j]==dict(a=cash-delta,b=delta,total=rnd(paid),remaining=cost-rnd(cost-left))
   if not cost or not income:assert r['models'][0]==r['models'][1]
print('3000 planned cases, 2 extra cases, 6 rejected inputs. PASS')
def different(row):
 return row['models'][0]['total']!=row['models'][1]['total']
differing=[rows for rows in seen[:3000] if any(map(different,rows))]
hidden=[rows for rows in differing if not different(rows[-1])]
print('Exploratory subset of 3000. Payment timing or totals differ:',len(differing),'Equal end totals despite different timing:',len(hidden))
assert (len(differing),len(hidden))==(734,69)
