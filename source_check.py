"""Offline example provenance, using Chrome, Playwright and PyMuPDF."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz,sys
base='--baseline' in sys.argv
def print_check(name,expected):
 data=p.pdf(format='A4')
 with fitz.open(stream=data,filetype='pdf') as doc:
  assert len(doc)==1
  text=' '.join(doc[0].get_text().split())
  assert expected in text,(expected,text[:320])
 if '--capture' in sys.argv:Path('../'+name+'.pdf').open('xb').write(data)
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome')
 p=b.new_page(offline=True,viewport=dict(width=390,height=844))
 p.set_default_timeout(3000)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('index.html').resolve().as_uri())
 p.click('#reset');p.select_option('#preset',index=4)
 p.locator('#b2').press('End');p.keyboard.press('Space');p.keyboard.press('Tab')
 assert p.input_value('#b2')=='150'
 assert ('Mar entered' if base else 'Mar example') in p.inner_text('#source')
 assert p.is_hidden('#clear')==base
 print_check('before' if base else 'after','Mar $150 (entered)' if base else 'Mar $150 (example)')
 if base:print('v007 error reproduced');sys.exit(0)
 for i in range(5):
  p.click('#reset');p.select_option('#preset',index=i)
  for k in range(3):
   field='#b'+str(k);raw=p.input_value(field)
   if not raw:continue
   for val in [' '+raw+' ',f'{float(raw):.2f}','0'+raw]:
    p.fill(field,val)
    assert ['Jan','Feb','Mar'][k]+' example' in p.inner_text('#source')
  p.click('#clear')
  assert all(p.input_value('#b'+str(k))=='' for k in range(3))
 p.click('#reset');p.select_option('#preset',index=4)
 p.fill('#b2','150.01');assert 'Mar entered' in p.inner_text('#source')
 p.click('#cent');p.click('#resume');assert p.input_value('#b2')=='150.01'
 p.fill('#b2','150.00');assert 'Mar example' in p.inner_text('#source')
 p.fill('#b1','20');p.click('#clear')
 assert p.input_value('#b1')=='20' and p.input_value('#b2')==''
 p.fill('#b2','150')
 print_check('manual','Feb $20 (entered) / Mar $150 (entered)')
 p.fill('#b2','150.009');print_check('invalid','Review unavailable.')
 p.click('#reset');p.fill('#b2','');p.fill('#b2','50')
 assert 'Mar entered' in p.inner_text('#source')
 p.click('#clear');assert p.input_value('#b2')=='50'
 p.fill('#share','40');p.fill('#cost','99.99')
 for i,x in enumerate(['100.01','0.99','100.01']):p.fill('#r'+str(i),x)
 p.fill('#b2','')
 print_check('wide','neither. Wider gap later: March has a wider gap ($40.01 vs $0.01). Pool first pays B $40.01 and B’s share first pays $0.')
 assert not errors
 print('5 presets, restoration, clear, entry, invalid, PDF PASS')
