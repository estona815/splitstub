"""Offline synthetic benchmark for SplitStub v009. Generated with OpenAI Codex.
Run python3 -B march.py PATH_TO_RELEASE with Playwright and both browsers.
All deals use multiples of $20, so every policy agrees on rounding.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import sys,os,re
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve()
names=['January','February','March']
cases=[]
for s,c,(a,b,d) in product([10,25,50,75,90],[60,100,200],product([0,40,80,120,160,300],repeat=3)):
    def payouts(pool):
        # Exact cents at each cutoff, then monthly differences
        totals=[max(0,(gross-c)*s if pool else gross*s-c*100) for gross in (0,a,a+b,a+b+d)]
        return [y-x for x,y in zip(totals,totals[1:])]
    x,y=payouts(True),payouts(False)
    if x[2]!=y[2]:continue
    valid=[i for i in [0,1] if x[i]!=y[i]]
    cases.append(([s,c,a,b,d,x[2]/100],valid))
script="""rows=>rows.map(row=>{
 const ids=['share','cost','r0','r1','r2','b2'];
 for(const i of ['b0','b1'])document.getElementById(i).value='';
 ids.forEach((id,i)=>document.getElementById(id).value=row[i]);
 document.getElementById('b2').dispatchEvent(new Event('input',{bubbles:true}));
 return [...document.querySelectorAll('#verdict > h3,#verdict > p')].map(e=>e.innerText).join(' | ');
})"""
print('March alone resolves',3240-len(cases),'remaining',len(cases))
with sync_playwright() as pw:
 for engine in (pw.chromium,pw.webkit):
    browser=engine.launch(executable_path=os.getenv('PLAYWRIGHT_WEBKIT_PATH') if engine==pw.webkit else None)
    page=browser.new_page()
    page.goto((root/'index.html').as_uri())
    page.context.set_offline(True)
    counts=Counter()
    for offset in range(0,len(cases),80):
        batch=cases[offset:offset+80]
        texts=page.evaluate(script,[v for v,_ in batch])
        assert len(texts)==len(batch)
        for (row,safe),txt in zip(batch,texts):
            m=re.search(r'(?:Request |Check )(January|February|March)(?: next| \||\.)',txt)
            pick=names.index(m[1]) if m else None
            high=int(row[3]>=row[2])
            for key,i in [('earliest',0),('newest',1),('highest',high),('app',pick)]:
                counts[key]+=i in safe
            counts['both' if len(safe)==2 else 'neither' if not safe else names[safe[0]]]+=1
            if safe and high not in safe and counts['examples']<2:
                print(row,txt)
                counts['examples']+=1
            assert (pick in safe if safe else pick is None),(row,safe,txt)
    print(engine.name,dict(counts))
    browser.close()
