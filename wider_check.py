"""Test the optional second hint and the exact-match rule, offline."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome')
 for width in [320,390,1220]:
  q=b.new_page(viewport={'width':width,'height':920},offline=True)
  q.set_default_timeout(2400)
  errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
  q.goto(Path('index.html').resolve().as_uri())
  q.click('#clear')
  for k,v in zip(['share','cost','r0','r1','r2'],['40','99.99','100.01','0.99','100.01']):q.fill('#'+k,v)
  verdict=q.inner_text('#verdict')
  assert 'Check January next.' in verdict and 'March has a wider gap ($40.01 vs $0.01)' in verdict,verdict
  assert 'Pool first also allows $40.' in verdict
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.evaluate("window.dispatchEvent(new Event('beforeprint'))")
  assert 'March has a wider gap' in q.text_content('#sheet')
  if '--capture' in sys.argv and width==390:
   Path('../hint-release.png').open('xb').write(q.locator('#verdict').screenshot())
  if '--capture' in sys.argv and width==1220:
   Path('gallery/05-wider.png').open('xb').write(q.screenshot(full_page=True))
  for amount,expected in [('40.01','Matches pool first'),('40.00','Pool first fits if each month is rounded separately'),('39.99','Neither rule fits'),('0','Matches B’s share first')]:
   q.fill('#b2',amount)
   if amount=='40.00':assert 'monthly rounding gives $40 instead of $40.01' in q.inner_text('#verdict')
   assert expected in q.inner_text('#verdict') and 'wider gap' not in q.inner_text('#verdict')
  q.fill('#b2','');assert q.inner_text('#verdict')==verdict
  q.select_option('#preset',label='March statement only')
  assert 'wider gap' not in q.inner_text('#verdict') and not errors
  print(width,'PASS')
  q.close()
 b.close()
