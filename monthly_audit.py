from pathlib import Path
import json,subprocess
from itertools import product
from fractions import Fraction as F
from collections import Counter
engine=Path('index.html').read_text().split('<script id="engine">')[1].split('</script>')[0]
cases=[];expected=[]
for share,cost,net in product([0,1,33,50,99,100],[0,1,100,300],product([0,1,99,100,101],repeat=3)):
 m=[];c=[]
 for j in range(2):
  left=F(cost);total=F(0);mm=[];cc=[]
  for v in net:
   rate=F(share,100)
   gross=v*rate if j else F(v)
   cut=min(gross,left);left-=cut
   part=(gross-cut)*(1 if j else rate)
   mm.append(roundup:=int(part+F(1,2)))
   cc.append(int(total+part+F(1,2))-int(total+F(1,2)))
   total+=part
  m.append(mm);c.append(cc)
 for row,mask in product(m+[[999]*3],range(1,8)):
  paid=[v if mask&(1<<i) else None for i,v in enumerate(row)]
  def fit(a):return all(v is None or v==x for x,v in zip(a,paid))
  expected.append([] if any(map(fit,c)) else [i for i in range(2) if fit(m[i])])
  cases.append([share,cost,net,paid])
js=engine+"""console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([s,c,n,p])=>monthlyOnly(simulate(s,c,n),p))))"""
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert out==expected and sum(bool(x) for x in out)==1550
print(Counter(map(tuple,out)))
for x in [[0],[1],[0,1]]:
 print(x,next((v for v,y in zip(cases,out) if y==x and None not in v[-1] and min(v[2])>0),None))
