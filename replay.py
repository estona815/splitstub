"""Run from this folder with Python 3.9+, Playwright and Chrome."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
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
def usd(n):
    return str(n//100)+(f'.{n%100:02d}' if n%100 else '')
cases=[]
counts=dict(all=0,identical=0,earliest=0,highest=0,ui=0,first_beats_high=0,high_beats_first=0)
for s,c,r in product([0,1,33,50,67,99,100],[0,1,5,10000],product([0,1,6000,12000],repeat=3)):
    a,b=[list(pay(s,c,r,p)) for p in (True,False)]
    diff=[i for i in range(3) if a[i]!=b[i]]
    for mask in range(1,8):
        missing=[i for i in range(3) if mask & (1<<i)]
        if not set(diff)<=set(missing):continue
        counts['all']+=1
        f=missing[0] in diff
        h=max(missing,key=r.__getitem__) in diff
        counts['earliest']+=f
        counts['highest']+=h
        counts['first_beats_high']+=f and not h
        counts['high_beats_first']+=h and not f
        if diff:
            j=diff[0]
            expected='Check '+['January','February','March'][j]+' next. B’s monthly payment would be $'+usd(a[j])+' under pool first or $'+usd(b[j])+' under B’s share first.'
        else:
            expected='Both schedules pay the same amounts'
            counts['identical']+=1
        cases.append(([str(s),usd(c),*map(usd,r)]+['' if i in missing else usd(a[i]) for i in range(3)],expected,bool(diff)))
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome')
    page=browser.new_page(offline=True)
    page.goto(Path('index.html').resolve().as_uri())
    for i in range(0,len(cases),100):
        observed=page.evaluate("""batch=>batch.map(values=>{
          fields.forEach((f,j)=>f.value=values[j])
          draw()
          return document.getElementById('verdict').textContent
        })""",[v for v,_,_ in cases[i:i+100]])
        assert len(observed)==len(cases[i:i+100])
        for (_,expected,diff),actual in zip(cases[i:i+100],observed):
            assert expected in actual,(expected,actual)
            counts['ui']+=diff
    browser.close()
print(json.dumps(counts))
