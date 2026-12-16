"""Synthetic USD cents. Exhaustive within the declared grid only. OpenAI Codex assisted."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json,subprocess
def tables(s,c,n):
    cumulative=[];monthly=[]
    for j in range(2):
        left=Fraction(c);previous=Fraction(0);a=[];b=[]
        for x in n:
            rate=Fraction(s,100)
            gross=x*rate if j else Fraction(x)
            cut=min(left,gross);left-=cut
            pay=(gross-cut)*(1 if j else rate)
            rnd=lambda v:int(v+Fraction(1,2))
            a.append(rnd(previous+pay)-rnd(previous))
            b.append(rnd(pay));previous+=pay
        cumulative.append(a);monthly.append(b)
    return cumulative,monthly
def cases():
    for s,c,n in product([1,33,40,50,67,99],[1,2,99,100],product([1,2,99,100,101],repeat=3)):
        a,b=tables(s,c,n)
        for mask in range(7):
            if any(mask>>i&1 and a[0][i]!=a[1][i] for i in range(3)):continue
            p=[a[0][i] if mask>>i&1 else None for i in range(3)]
            k=next((i for i in range(3) if p[i]==None and a[0][i]!=a[1][i]),None)
            if k is None:continue
            other=[j for j in range(2) if all(x is None or x==b[j][i] for i,x in enumerate(p)) and b[j][k] not in (a[0][k],a[1][k])]
            yield [s,c,n,p,k,other]
if __name__=='__main__':
    rows=list(cases())
    print(len(rows),sum(bool(x[-1]) for x in rows))
    assert len(rows)==7448 and sum(bool(x[-1]) for x in rows)==104

    engine=Path('index.html').read_text().split('<script id="engine">')[1].split('</script>')[0]
    script=engine+'''const input=JSON.parse(require("fs").readFileSync(0,"utf8"));
console.log(JSON.stringify(input.map(([s,c,n,p,k])=>extraPayments(simulate(s,c,n),p,k))))'''
    out=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(rows).encode()))
    assert out==[x[-1] for x in rows]
    print('All first hints matched independent rational calculations.')
