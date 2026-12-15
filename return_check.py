"""Run from the extracted folder. Requires Playwright with Chrome or WebKit."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as w:
 wk='--webkit' in sys.argv
 for width in (360,1280):
  b=w.webkit.launch(executable_path=sys.argv[-1]) if wk else w.chromium.launch(channel='chrome')
  p=b.new_page(viewport={'width':width,'height':800})
  p.set_default_timeout(2400)
  p.route('http://**',lambda r:r.abort())
  p.route('https://**',lambda r:r.abort())
  p.goto(Path('index.html').resolve().as_uri())
  def read():
   p.evaluate("dispatchEvent(new Event('beforeprint'))")
   return p.evaluate("""()=>[...[...document.querySelectorAll('input[inputmode]')].map(f=>f.value),document.querySelector('#cumulative').checked,document.querySelector('details').open,...['warning','source','verdict','results','ledger','sheet'].map(k=>document.getElementById(k).textContent)]""")
  original=read()
  p.fill('#r1','160');p.fill('#r2','300')
  p.fill('#b1','0');p.fill('#b2','')
  p.locator('details summary').first.click()
  p.locator('#cumulative').check()
  saved=read()
  assert saved[5:8]==['0','0',''] and 'Jan example' in saved[11] and 'Feb entered' in saved[11] and 'Mar unknown' in saved[11]
  p.click('#cent')
  assert read()[1]=='0.01'
  p.select_option('#preset',index=1)
  if '--baseline' in sys.argv:
   assert read()!=saved and not p.locator('#resume').count()
   print(width,'before',saved[:10],'after',read()[:10]);p.close();continue
  p.fill('#cost','37')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#resume')
  assert read()==saved and p.locator('#resume').is_hidden()
  p.click('#clear')
  assert read()[5:8]==['','0','']
  p.fill('#share','101')
  invalid=read()
  p.select_option('#preset',index=0)
  p.click('#resume')
  assert read()==invalid and 'Review unavailable' in read()[-1]
  p.click('#cent');p.click('#reset')
  assert read()[:9]==original[:9] and p.locator('#resume').is_hidden()
  p.fill('#b1','0');p.click('#cent');p.reload()
  assert p.locator('#resume').is_hidden() and read()[:9]==original[:9]
  print('webkit' if wk else 'chrome',width,'restored and cleared')
  b.close()
