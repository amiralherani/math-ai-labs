"""Run every check and write RESULTS.md. Exit code 1 if any check fails."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'checks'))
import common, part2, part3, part4, part5

for m in (part2, part3, part4, part5):
    m.run()

def fmt(x):
    xs = x if isinstance(x, (list, tuple)) else [x]
    return ', '.join(f'{v:.6g}' if isinstance(v, float) else str(v) for v in xs)

lines = ['# Results', '', '| ID | Section | Check | Book | Computed | Status |', '|---|---|---|---|---|---|']
fails = 0
for r in common.RESULTS:
    st = 'OK' if r['ok'] else 'FAIL'
    fails += not r['ok']
    lines.append(f"| {r['id']} | {r['section']} | {r['title_en']} | {fmt(r['expected'])} | {fmt(r['computed'])} | {st} |")
    print(f"{st:4}  {r['id']:12} {r['title_en']}")
lines += ['', f'{len(common.RESULTS) - fails} of {len(common.RESULTS)} checks passed.']
open(os.path.join(os.path.dirname(__file__), 'RESULTS.md'), 'w').write('\n'.join(lines) + '\n')
print(f'\n{len(common.RESULTS) - fails}/{len(common.RESULTS)} passed')
sys.exit(1 if fails else 0)
