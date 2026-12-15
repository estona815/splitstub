from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz
with sync_playwright() as w:
 b=w.chromium.launch(channel="chrome")
 for width in (320,1280):
  p=b.new_page(offline=True,viewport=dict(width=width,height=850))
  p.goto(Path("index.html").resolve().as_uri())
  p.select_option("#preset",label="Rounding trap")
  msg="Check rounding before choosing a rule"
  assert msg in p.inner_text("#verdict") and "Mar example" in p.inner_text("#source")
  assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
  for fmt in ["A4","Letter"]:
   pdf=fitz.open(stream=p.pdf(format=fmt),filetype="pdf")
   assert len(pdf)==1 and msg in pdf[0].get_text()
  p.fill("#b1","0.50")
  assert "Matches B’s share first" in p.inner_text("#verdict")
  p.select_option("#preset",index=0)
  p.click("#resume")
  assert p.input_value("#b1")=="0.50"
  print(width,"PASS")
  p.close()
 b.close()
