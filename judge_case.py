"""Offline gallery walkthrough. Run with Playwright and Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
def walk(page,manual):
 def state():
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  return page.evaluate("""()=>[...Array.from(document.querySelectorAll('input[inputmode]'),n=>n.value),...['results','verdict','ledger'].map(k=>document.getElementById(k).innerText)]""")
 if manual:
  page.click('#clear')
  for k,v in [('r1','160'),('r2','300'),('b2','150')]:page.fill('#'+k,v)
 else:page.select_option('#preset',label='March statement only')
 states=[]
 for i,(payment,title,name) in enumerate([('', 'Both rules fit','ambiguous'),('20','Matches B’s share first','payment'),('45','Neither rule fits','neither'),(None,'','cent')],1):
  if payment:page.fill('#b1',payment)
  if payment is None:page.click('#cent')
  row=state();states.append(row)
  assert title in row[9],row[9]
  if i==1:
   assert row[:8]==['50','100','80','160','300','','','150']
   assert 'Check February next.' in row[9] and '$70 under pool first or $20 under B’s share first.' in row[9]
   if not manual:assert 'Mar example' in page.inner_text('#source')
  if i==4:assert 'First difference' in row[8] and row[1]=='0.01'
  if not manual and '--capture' in sys.argv and page.viewport_size['width']==1220:
   path=Path('gallery')/f'{i:02d}-{name}.png'
   path.open('xb').write(page.screenshot(full_page=True,animations='disabled'))
 if not manual:
  page.click('#resume');assert state()==states[2]
  page.click('#clear');assert state()[5:8]==['','45','']
  page.click('#reset');assert state()[2:5]==['80','60','100']
 return states
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome')
 for width in (360,1220):
  p=b.new_page(offline=True,viewport={'width':width,'height':810})
  def start(path):
   p.goto(Path(path).resolve().as_uri());p.wait_for_load_state()
  start('index.html');manual=walk(p,True)
  if '--baseline' in sys.argv:
   start('../baseline.html');assert manual==walk(p,True)
  start('index.html');assert walk(p,False)==manual
  print(width,'identical payments, verdicts and ledgers')
  p.close()
 b.close()
