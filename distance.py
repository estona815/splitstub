"""Usage: python3 -B study.py . Python 3.9+ and Node.js."""
import json,subprocess,itertools
from fractions import Fraction as F
from pathlib import Path
engine=Path('index.html').read_text().split('<script id="engine">')[1].split('</script>')[0]
def pay(s,c,r,pool):
    left=F(c)
    entitlement=F()
    for n in r:
        pot=F(n) if pool else F(n*s,100)
        used=min(left,pot)
        left-=used
        before=int(entitlement+F(1,2))
        entitlement+=(pot-used)*(F(s,100) if pool else 1)
        yield int(entitlement+F(1,2))-before
def study(shares,costs,cash):
 inp=list(itertools.product(shares,costs,itertools.product(cash,repeat=3)))
 js=engine+"""console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>simulate(...x).map(r=>r.models.map(m=>m.b)))))"""
 out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(inp).encode()))
 assert len(inp)==len(out)
 total=distinct=shifted=delay=0
 scores={k:[0,0] for k in (0,1,5)}
 pick=None
 for (s,c,n),rows in zip(inp,out):
  assert rows==[list(v) for v in zip(pay(s,c,n,True),pay(s,c,n,False))]
  gaps=[abs(x-y) for x,y in rows]
  for mask in range(1,8):
   if any(d and not mask>>i&1 for i,d in enumerate(gaps)):continue
   total+=1
   months=[i for i in range(3) if mask>>i&1]
   first=next((i for i in months if gaps[i]),months[0])
   biggest=max(months,key=gaps.__getitem__)
   distinct+=int(gaps[first]>0)
   shifted+=int(first!=biggest)
   delay+=biggest-first
   for e in scores:
    for j,i in enumerate((first,biggest)):
     x,y=rows[i]
     disjoint=set(range(max(0,x-e),x+e+1)).isdisjoint(range(max(0,y-e),y+e+1))
     assert disjoint==(gaps[i]>2*e)
     scores[e][j]+=disjoint
   if gaps[first]==1 and gaps[biggest]>1 and (pick is None or gaps[biggest]>pick['gap']):
    pick=dict(share=s,cost=c,net=n,missing=months,rows=rows,gap=gaps[biggest],first=first,largest=biggest)
 return dict(total=total,distinct=distinct,scores=scores,shifted=shifted,delay_months=delay,example=pick)
a=study([0,1,33,50,67,99,100],[0,1,5,10000],[0,1,6000,12000])
assert (a['total'],a['distinct'])==(10342,2103)
b=study([25,40,60,75],[2,50,9999],[25,99,2500,10001])
print(json.dumps(dict(original=a,separate=b)))
