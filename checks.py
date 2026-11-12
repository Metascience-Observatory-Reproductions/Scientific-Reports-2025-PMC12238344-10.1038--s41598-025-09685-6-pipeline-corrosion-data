"""Consistency checks for Table 2 of Xu, Huang & Zhao (2025), Sci Rep 15:24498 (NumPy only).

1. Ranges and signs of the reproduced columns (X1-X5).
2. Stream alignment: MATLAB's randn draws from the same Mersenne Twister doubles as rand. This
   locates the double each exported randn value starts at, which ties X3-X5 to the rand columns
   X1-X2 as one program.
3. Columns X6-X8: same order as three blocks of rand draws, but not an affine map of them.
4. Column Y: close to a linear function of the X columns.
"""

import csv
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'table2_overseas_pipelines.csv', encoding='utf-8')))
COLS = ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7', 'X8', 'Y']
T = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
NDRAW = 20000
u = np.random.RandomState(9).random_sample(NDRAW)          # MATLAB rng(9); rand
z = np.array([float(r['randn']) for r in csv.DictReader(open(HERE / 'matlab_randn_seed9.csv', encoding='utf-8'))])


def ranks(x):
    r = np.empty(len(x))
    r[np.argsort(x, kind='stable')] = np.arange(len(x))
    return r


def spearman(x, y):
    a, b = ranks(x) - (len(x) - 1) / 2, ranks(y) - (len(y) - 1) / 2
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


print('1. Ranges and signs of the reproduced columns')
print(f'   X1 printed range {T["X1"].min():.2f}-{T["X1"].max():.2f}; recipe range 108.9-121.3')
print(f'   X2 printed range {T["X2"].min():.4f}-{T["X2"].max():.4f}; recipe range 6.03-6.98')
raw3 = 0.04669 + 0.026712 * z[564:584]
neg = [i + 1 for i in np.flatnonzero(raw3 < 0)]
print(f'   X3: 0.04669 + 0.026712*randn is negative in rows {neg} '
      f'({", ".join(f"{raw3[i - 1]:.4f}" for i in neg)}); the table prints '
      f'{", ".join(rows[i - 1]["X3"] for i in neg)}, the absolute values.')
signed_ok = sum(abs(float(rows[i]['X3']) - raw3[i]) <= 5e-5 for i in range(20))
print(f'   Without abs(), {signed_ok} of 20 X3 cells match; with abs(), 20 of 20.')

print('\n2. Where each MATLAB randn value starts in the Mersenne Twister stream')
# The double rand returns is (a>>5 * 2^26 + b>>6) / 2^53 for two 32-bit words a, b. MATLAB's
# randn (a 256-layer ziggurat) usually uses one such double: value = (2*u - 1) * W[layer], with
# layer = the top 8 bits of b (bits 18-25 of the double's low 26 bits). Rare rejections use
# extra doubles. Learn W from the data, then walk the exported values along the stream.
m = np.round(u * 2.0 ** 53).astype(np.int64)
layer = (m & (2 ** 26 - 1)) >> 18
votes = Counter()
for k in range(len(z)):
    for j in range(k, k + 40):
        r = z[k] / (2 * u[j] - 1)
        if r > 0:
            votes[(int(layer[j]), round(r, 7))] += 1
W = {}
for (lay, w), c in votes.most_common():
    if lay not in W and c >= 3:
        W[lay] = w
start, p, fast = [], 0, 0
for k in range(len(z)):
    hit = None
    for j in range(p, p + 12):
        if layer[j] in W and abs(z[k] - (2 * u[j] - 1) * W[layer[j]]) <= 1e-6 * max(1.0, abs(z[k])):
            hit = j
            break
    start.append(hit)
    if hit is not None:
        p = hit + 1
        fast += 1
print(f'   {len(W)} layer widths learned; {fast} of {len(z)} exported randn values are one-double draws located in the stream.')
for k, what in ((564, 'X3 row 1'), (849, 'X4 row 1'), (1134, 'X5 row 1'), (1419, 'first draw after X5')):
    print(f'   randn value {k + 1:>4} ({what}) starts at double {start[k] + 1}')
print('   X1 starts at double 1 and X2 at double 286 (two rand(285,1) calls use doubles 1-570), so randn\n'
      '   calls that follow in the same program start at double 571, which is where randn value 565 starts.\n'
      '   X4 starts 285 randn values after X3, and X5 285 after X4.')

print('\n3. Columns X6, X7, X8: draw order without an affine map')
for c, off in (('X6', 4868), ('X7', 5153), ('X8', 5438)):
    y = T[c]
    rho = [spearman(y, u[o:o + 20]) for o in range(NDRAW - 20)]
    others = max(abs(r) for o, r in enumerate(rho) if o != off)
    A = np.vstack([np.ones(20), u[off:off + 20]]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    resid = np.abs(A @ coef - y).max()
    dec = len(rows[0][c].split('.')[1])
    print(f'   {c}: Spearman rho with rand draws {off + 1}-{off + 20} = {rho[off]:.4f}; '
          f'largest |rho| at any other of {NDRAW - 21} offsets = {others:.3f}; '
          f'best affine fit misses by up to {resid:.5f} (printed half-step {0.5 * 10 ** -dec:.5f})')
print('   The three blocks start 285 draws apart (4869, 5154, 5439), the same spacing as X1 -> X2.')
print(f'   Gap between the first draw after X5 (double {start[1419] + 1}) and X6 (double 4869): {4868 - start[1419]} doubles.')
rho = [abs(spearman(T['Y'], u[o:o + 20])) for o in range(NDRAW - 20)]
print(f'   for comparison, Y: largest |rho| with any block of 20 rand draws = {max(rho):.3f}')

print('\n4. Column Y against the X columns (least squares on the printed values)')
for sub in (['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7', 'X8'], ['X1', 'X2', 'X4', 'X5', 'X6', 'X7'], ['X1', 'X4', 'X5']):
    A = np.vstack([np.ones(20)] + [T[c] for c in sub]).T
    coef = np.linalg.lstsq(A, T['Y'], rcond=None)[0]
    res = T['Y'] - A @ coef
    r2 = 1 - (res @ res) / ((T['Y'] - T['Y'].mean()) @ (T['Y'] - T['Y'].mean()))
    print(f'   Y ~ {" + ".join(sub)}: R^2 = {r2:.4f}, largest residual {np.abs(res).max():.5f} '
          f'(Y printed to 4 decimals, range {T["Y"].min():.4f}-{T["Y"].max():.4f})')
