"""Regenerate Table 2, columns X1-X5, of Xu, Huang & Zhao (2025), Sci Rep 15:24498, and compare
every printed cell.

The recipe is one MATLAB program, seeded once:

    rng(9)
    X1 = 108.9 + 12.4*rand(285,1);               % operating temperature (deg C)
    X2 = 6.03 + 0.95*rand(285,1);                 % pH
    X3 = abs(0.04669 + 0.026712*randn(285,1));    % O2 concentration (mg/L)
    X4 = 3.31593 + 1.30808*randn(285,1);          % CO2 concentration (mg/L)
    X5 = 37.1202 + 0.7547*randn(285,1);           % S concentration (mg/L)

Table 2 prints the first 20 rows of each column.

`rand` after rng(9) is bit-identical to NumPy's RandomState(9).random_sample(), so X1 and X2 are
computed here. MATLAB's `randn` (its ziggurat transform of the same Mersenne Twister stream) has
no NumPy equivalent, so its values are read from `matlab_randn_seed9.csv`: the first 1,500
values of `rng(9); randn(1500,1)`, exported from MATLAB R2026b. Run `replay.m` in MATLAB to
regenerate them directly. In the combined program the randn calls start right after the 570
rand draws; `checks.py` (check 2) shows that MATLAB's randn value number 565 is the first one
computed from double number 571, so X3 is randn values 565-849, X4 is 850-1134 and X5 is
1135-1419 of that file.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every cell equals the generated value rounded to the printed number of decimals.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 285   # draws per column implied by the stream positions (see README, Technical notes)

# --- rand: MATLAB rng(9); rand  ==  NumPy RandomState(9).random_sample
rs = np.random.RandomState(9)
X1 = 108.9 + 12.4 * rs.random_sample(N)      # draws 1-285
X2 = 6.03 + 0.95 * rs.random_sample(N)       # draws 286-570

# --- randn: MATLAB's own values, exported (no NumPy equivalent)
randn = np.array([float(r['randn']) for r in csv.DictReader(open(HERE / 'matlab_randn_seed9.csv', encoding='utf-8'))])
START = 564                                   # 0-based: randn value 565 starts at double 571
X3 = np.abs(0.04669 + 0.026712 * randn[START:START + N])
X4 = 3.31593 + 1.30808 * randn[START + N:START + 2 * N]
X5 = 37.1202 + 0.7547 * randn[START + 2 * N:START + 3 * N]
GEN = {'X1': X1, 'X2': X2, 'X3': X3, 'X4': X4, 'X5': X5}

rows = list(csv.DictReader(open(HERE / 'table2_overseas_pipelines.csv', encoding='utf-8')))
out, ok, n = [], 0, 0
per = {c: 0 for c in GEN}
for i, r in enumerate(rows):
    rec = {'Serial Number': r['Serial Number']}
    for c, g in GEN.items():
        text = r[c]
        dec = len(text.split('.')[1]) if '.' in text else 0
        pub, gen = float(text), float(g[i])
        good = round(gen, dec) == round(pub, dec) and abs(pub - gen) <= 0.5 * 10 ** -dec + 1e-12
        d = pub - gen
        rec.update({f'{c}_published': text, f'{c}_generated': repr(gen), f'{c}_diff': '0' if d == 0 else f'{d:.2e}'})
        ok += good
        per[c] += good
        n += 1
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in GEN:
    print(f'{c}: {per[c]} of {len(rows)} cells reproduced')
print(f'\n{ok} of {n} published cells in Table 2 (columns X1-X5, rows 1-20) reproduced at the printed precision.')
sys.exit(0 if ok == n else 1)
