"""Compare a newest-first request with the visible calculator verdict.
Run python3 -B recent_month.py <folder containing index.html and request_lengths.py>.
Synthetic, fixed-policy schedules only. Requires Playwright Chromium and WebKit.
Generated with OpenAI Codex under participant direction.
"""
import os, sys, re
from collections import Counter
from itertools import product
from fractions import Fraction
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
from request_lengths import path
months=['January','February','March']
def records():
    for share,bill,rev in product([0,1,33,50,99,100],[0,1,100,300],product([0,1,99,100,101],repeat=3)):
        groups=[{tuple(path(Fraction(share,100),bill,rev,p,c,e)) for c,e in product([True,False],repeat=2)} for p in [True,False]]
        seen=set()
        for r,mask in product(sorted(set.union(*groups)),range(7)):
            known=tuple(r[i] if mask & (1<<i) else None for i in range(3))
            if known in seen:continue
            seen.add(known)
            fits=[{t for t in g if all(x is None or x==y for x,y in zip(known,t))} for g in groups]
            if not all(fits):continue
            missing=[i for i,x in enumerate(known) if x is None]
            safe=[i for i in missing if {t[i] for t in fits[0]}.isdisjoint(t[i] for t in fits[1])]
            yield [share,bill,*rev,*known],safe,max(missing)
script="""cases=>cases.map(values=>{
  const ids=['share','cost','r0','r1','r2','b0','b1','b2'];
  values.forEach((v,i)=>document.getElementById(ids[i]).value=v===null?'':i?(v/100).toFixed(2):String(v));
  document.getElementById('b2').dispatchEvent(new Event('input',{bubbles:true}));
  return Array.from(document.querySelectorAll('#verdict > h3,#verdict > p'),e=>e.textContent).join(' | ')
})"""
cases=list(records())
print('Ambiguous records',len(cases))
with sync_playwright() as pw:
 for eng in [pw.chromium,pw.webkit]:
    b=eng.launch(executable_path=os.getenv('PLAYWRIGHT_WEBKIT_PATH') if eng==pw.webkit else None)
    p=b.new_page()
    p.goto((root/'index.html').as_uri())
    p.context.set_offline(True)
    count=Counter()
    for start in range(0,len(cases),120):
        batch=cases[start:start+120]
        texts=p.evaluate(script,[a for a,_,_ in batch])
        assert len(texts)==len(batch)
        for (inputs,safe,newest),text in zip(batch,texts):
            match=re.search(r'(?:Request |Check )(January|February|March)(?: next| \||\.)',text)
            pick=months.index(match.group(1)) if match else None
            count['newest separates']+=newest in safe
            count['single possible']+=bool(safe)
            count['first UI request separates']+=pick in safe
            if safe and newest not in safe and pick in safe:
                count['rescued '+months[pick]]+=1
                if count['rescued '+months[pick]]==1:print('Example',inputs,text)
            if (safe or pick is not None) and pick not in safe:
                count['inspect']+=1
                if count['inspect']<=3:print('Inspect',inputs,safe,text)
    b.close()
    print(eng.name,dict(count))
