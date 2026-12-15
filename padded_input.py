"""Synthetic browser text entry. Does not access the system clipboard."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as w:
 engine=w.webkit if '--webkit' in sys.argv else w.chromium
 opts={'executable_path':sys.argv[-1]} if engine==w.webkit else {'channel':'chrome'}
 b=engine.launch(**opts)
 p=b.new_page(viewport=dict(width=360,height=800))
 p.set_default_timeout(3000)
 p.route('http://**',lambda r:r.abort())
 p.route('https://**',lambda r:r.abort())
 p.goto(Path('index.html').resolve().as_uri())
 def enter(key,x):
  t=p.locator('#'+key);t.select_text();p.keyboard.insert_text(x);t.press('Tab')
  return t.input_value()
 def paper():
  p.evaluate("dispatchEvent(new Event('beforeprint'))")
  return p.text_content('#sheet')
 for n in (0,29,30,31,32,33,128):
  p.click('#reset')
  assert enter('b1',' '*n+'200')=='200'
  assert 'Neither rule fits' in p.inner_text('#verdict') and '$200' in p.inner_text('#verdict')
  if p.locator('#source').count():
   assert 'Feb entered' in p.inner_text('#source')
   assert '$200' in paper()
  assert enter('b1',' '*n+'20.099')=='20.099'
  assert p.get_attribute('#b1','aria-invalid')=='true'
  assert 'Matches pool' not in p.inner_text('#verdict')
  if p.locator('#sheet').count():assert 'Review unavailable' in paper()
  assert enter('b1',' '*n+'20  ')=='20'
  assert 'Matches pool' in p.inner_text('#verdict')
 for k in p.locator('input[inputmode]').evaluate_all('els=>els.map(x=>x.id)'):
  p.click('#reset')
  bad='101' if k=='share' else '1000000'
  assert enter(k,' '*30+bad)==bad
  assert p.get_attribute('#'+k,'aria-invalid')=='true',k
  if p.locator('#sheet').count():assert 'Review unavailable' in paper()
  assert enter(k,' '*29+'0')=='0'
  assert p.get_attribute('#'+k,'aria-invalid')!='true'
 p.click('#reset')
 for value in ['2\n0','2\t0','2\r\n0']:
  enter('b1',value);assert p.get_attribute('#b1','aria-invalid')=='true'
 print(engine.name,'complete inputs verified',flush=True)
 b.close()
