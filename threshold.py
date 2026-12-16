"""March-only SplitStub audit. All payments in cents. Created with OpenAI Codex."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import os
import re

from request_lengths import path, shortest


def records(shares, bills, revenues):
    """Keep each distinct ambiguous March payment once per deal."""
    for pct, bill, rev in product(shares, bills, product(revenues, repeat=3)):
        groups = [{tuple(path(Fraction(pct, 100), bill, rev, pool, cumulative, even))
                   for cumulative, even in product([False, True], repeat=2)}
                  for pool in [True, False]]
        for march in sorted({p[2] for p in groups[0]} & {p[2] for p in groups[1]}):
            a, b = [{p for p in group if p[2] == march} for group in groups]
            valid = [i for i in (0, 1) if {p[i] for p in a}.isdisjoint(p[i] for p in b)]
            # Independently check joint requests. Neither grid needs a pair.
            assert shortest([a, b], [None, None, march]) == [(i,) for i in valid]
            assert bool(a & b) == (not valid)
            first = next((i for i in (0, 1) if sum(rev[:i+1]) > bill), None)
            yield [pct, bill, *rev, march], valid, first


def summarize(label, rows, expected):
    scores = (len(rows), sum(first in valid for _, valid, first in rows),
              sum(bool(valid) for _, valid, _ in rows))
    print(label, 'ambiguous / shortcut / separable', scores)
    assert scores == expected


READ = """batch => batch.map(([row]) => {
  const get = id => document.getElementById(id)
  get('b0').value = get('b1').value = ''
  const ids = ['share','cost','r0','r1','r2','b2']
  ids.forEach((id,i) => get(id).value = i ? (row[i]/100).toFixed(2) : row[i])
  get('b2').dispatchEvent(new Event('input', {bubbles:true}))
  const primary = Array.from(document.querySelectorAll('#verdict > h3, #verdict > p'),
                             node => node.innerText)
  return [get('warning').innerText, primary]
})"""


def browser_check(grids):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        for engine in (pw.chromium, pw.webkit):
            browser = engine.launch(executable_path=os.getenv('PLAYWRIGHT_WEBKIT_PATH')
                                    if engine == pw.webkit else None)
            try:
                page = browser.new_page()
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.goto(Path(__file__).resolve().with_name('index.html').as_uri())
                page.context.set_offline(True)
                for rows in grids:
                    counts = Counter()
                    for start in range(0, len(rows), 100):
                        batch = rows[start:start+100]
                        outputs = page.evaluate(READ, batch)
                        assert len(outputs) == len(batch)
                        for (row, valid, _), (warning, parts) in zip(batch, outputs):
                            assert not warning and parts and parts[0], (row, warning, parts)
                            picks = re.findall(r'(?<!\w)(?:Check |Request )(January|February)(?: next|[.]|$)',
                                               '\n'.join(parts), re.MULTILINE)
                            assert len(picks) == int(bool(valid)), (row, valid, parts)
                            if picks:
                                assert int(picks[0] == 'February') in valid, (row, parts)
                            counts[picks[0] if picks else 'no single request'] += 1
                    print(engine.name, len(rows), dict(counts))
                assert not errors, errors
            finally:
                browser.close()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so verification is enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', action='store_true')
    options = parser.parse_args()
    whole = list(records([10,25,50,75,90], [6000,10000,20000], [0,4000,8000,12000,16000,30000]))
    cents = list(records([0,1,33,50,99,100], [0,1,100,300], [0,1,99,100,101]))
    summarize('Whole dollars', whole, (1895,1560,1560))
    summarize('Cents', cents, (2922,379,412))
    assert ([1,100,101,99,0,0], [1], 0) in cents
    print('1% share, 100-cent cost, revenue 101/99/0, March paid 0. Request February.')
    if options.browser:
        browser_check([whole, cents])
