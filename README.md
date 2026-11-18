# Reproducing data in "Prediction of the corrosion rates of subsea pipelines via KPCA" with a random number generator

## Summary

- **What is reproduced.** Five of the nine columns of Table 2 (X1–X5, rows 1–20): all 100
  printed cells, to every printed digit.
- **The recipe.** One MATLAB program seeded with `rng(9)`. It draws two uniform columns with
  `rand`, then three normal columns with `randn`, 285 values per column. The O<sub>2</sub> column (X3) is
  the absolute value of its normal draws.
- **What the paper says.** Table 2 shows "Corrosion rate data for selected overseas oil and gas
  pipelines", described as data from a 2023 dissertation (reference 31). The paper does not say
  that any values were simulated.
- **The other columns.** X6, X7 and X8 are in exactly the same order as three later blocks of
  `rand` draws, 285 draws apart, but are not an affine map of them, so they are not counted as
  reproduced. Y is not reproduced.

## Paper

Shiqi Xu, Changhe Huang, Hongda Zhao. "Prediction of the corrosion rates of subsea pipelines via
KPCA." *Scientific Reports* 15, 24498 (2025). Received 12 November 2024, accepted 30 June 2025,
published 8 July 2025. [doi:10.1038/s41598-025-09685-6](https://doi.org/10.1038/s41598-025-09685-6) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12238344).

## Table

The paper compares machine-learning models (KPCA, NGO and LSSVM in combination) for predicting
pipeline corrosion rates on three datasets. Data 2 is introduced in "Dataset segmentation":

> "The data 2 in this paper are 100 overseas oil and gas pipelines corrosion data from reference
> 31; some of the data values are shown in Tables 2, 80 of which are chosen as the training set,
> and the remaining 20 of which are used as the test set for model prediction and error checking."

- **Table 2**, "Corrosion rate data for selected overseas oil and gas pipelines.", prints 20 rows
  with columns X1–X8 and Y.
- Its footnote names the columns: "X1 is the operating temperature (°C), X2 is the pH, X3 is the
  O2 concentration (mg·L−1), X4 is the CO2 concentration (mg·L−1), X5 is the S concentration
  (mg·L−1), X6 is the N2 concentration (mg·L−1), X7 is the operating pressure (MPa), and Y is the
  process pipeline corrosion rate value (mm.a−1)." X8 is not described.
- Reference 31 is "Ya.Z. Research on corrosion rate prediction model of overseas oil and gas
  pipelines. D. China University of Petroleum (Beijing), 2023". The data availability
  statement gives "(Data 2 from paper 31: https://doi.org/10.27643/d.cnki.gsybu.2023.000192)".
- Table 10 reports the models' results on Data 2. The paper ran its KPCA in "MATLAB 2020a".
  It does not mention simulated, random or synthetic data for any dataset.

## Finding

These lines reproduce columns X1–X5 of Table 2, rows 1–20, in MATLAB:

```matlab
rng(9)
X1 = 108.9 + 12.4*rand(285,1);               % operating temperature (°C)
X2 = 6.03 + 0.95*rand(285,1);                 % pH
X3 = abs(0.04669 + 0.026712*randn(285,1));    % O2 concentration (mg/L)
X4 = 3.31593 + 1.30808*randn(285,1);          % CO2 concentration (mg/L)
X5 = 37.1202 + 0.7547*randn(285,1);           % S concentration (mg/L)
```

- **Distributions.** X1 is uniform between 108.9 and 121.3 °C, and X2 (pH) is uniform between
  6.03 and 6.98. X3, X4 and X5 are normal, with means 0.04669, 3.31593 and 37.1202 and standard
  deviations 0.026712, 1.30808 and 0.7547.
- **The parameters** are the shortest decimals that reproduce every printed digit. The normal
  ones are not round; the program may have used longer values, such as a computed mean and SD.
- **Absolute values in X3.** In rows 6 and 9 the normal draw for X3 is negative (−0.0469 and
  −0.0153). The table prints 0.0469 and 0.0153. Without `abs()`, 18 of the 20 X3 cells match.
- **One stream, in order.** The five columns follow one another in a single stream seeded once.
  Row 1 of each column is draw 1, 286, 571, 856 and 1141 of the program, counting 285 values per
  column. Only the first 20 values of each column are printed.
- **Not described as simulated.** The paper presents these rows as data from a cited
  dissertation.

Run `python replay.py` (NumPy, plus MATLAB's exported `randn` values). It writes `compare.csv`
and prints:

```
100 of 100 published cells in Table 2 (columns X1-X5, rows 1-20) reproduced at the printed precision.
```

`replay.m` (MATLAB or Octave) prints the same count.

### Published vs generated values

Table 2, rows 1–20, columns X1–X5. "Generated" is the recipe's output rounded to the decimals
the table prints. All 100 pairs are identical.

<table>
  <thead>
    <tr>
      <th rowspan="2">Serial Number</th>
      <th colspan="2">X1 temperature (°C)</th>
      <th colspan="2">X2 pH</th>
      <th colspan="2">X3 O<sub>2</sub> (mg·L<sup>−1</sup>)</th>
      <th colspan="2">X4 CO<sub>2</sub> (mg·L<sup>−1</sup>)</th>
      <th colspan="2">X5 S (mg·L<sup>−1</sup>)</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>109.03</td><td>109.03</td><td>6.5100</td><td>6.5100</td><td>0.0717</td><td>0.0717</td><td>1.1824</td><td>1.1824</td><td>35.887</td><td>35.887</td></tr>
    <tr><td>2</td><td>115.12</td><td>115.12</td><td>6.3578</td><td>6.3578</td><td>0.0370</td><td>0.0370</td><td>1.6696</td><td>1.6696</td><td>37.932</td><td>37.932</td></tr>
    <tr><td>3</td><td>115.05</td><td>115.05</td><td>6.2169</td><td>6.2169</td><td>0.0838</td><td>0.0838</td><td>3.2597</td><td>3.2597</td><td>37.306</td><td>37.306</td></tr>
    <tr><td>4</td><td>110.56</td><td>110.56</td><td>6.3860</td><td>6.3860</td><td>0.1065</td><td>0.1065</td><td>1.4988</td><td>1.4988</td><td>36.520</td><td>36.520</td></tr>
    <tr><td>5</td><td>110.66</td><td>110.66</td><td>6.5301</td><td>6.5301</td><td>0.0535</td><td>0.0535</td><td>2.5883</td><td>2.5883</td><td>37.896</td><td>37.896</td></tr>
    <tr><td>6</td><td>111.61</td><td>111.61</td><td>6.7053</td><td>6.7053</td><td>0.0469</td><td>0.0469</td><td>2.3399</td><td>2.3399</td><td>37.767</td><td>37.767</td></tr>
    <tr><td>7</td><td>114.09</td><td>114.09</td><td>6.5905</td><td>6.5905</td><td>0.0565</td><td>0.0565</td><td>4.8084</td><td>4.8084</td><td>37.097</td><td>37.097</td></tr>
    <tr><td>8</td><td>111.98</td><td>111.98</td><td>6.6371</td><td>6.6371</td><td>0.0581</td><td>0.0581</td><td>3.4667</td><td>3.4667</td><td>37.389</td><td>37.389</td></tr>
    <tr><td>9</td><td>109.94</td><td>109.94</td><td>6.6036</td><td>6.6036</td><td>0.0153</td><td>0.0153</td><td>0.3675</td><td>0.3675</td><td>36.282</td><td>36.282</td></tr>
    <tr><td>10</td><td>113.18</td><td>113.18</td><td>6.3849</td><td>6.3849</td><td>0.0608</td><td>0.0608</td><td>4.3186</td><td>4.3186</td><td>37.838</td><td>37.838</td></tr>
    <tr><td>11</td><td>110.97</td><td>110.97</td><td>6.3393</td><td>6.3393</td><td>0.0507</td><td>0.0507</td><td>4.0981</td><td>4.0981</td><td>37.618</td><td>37.618</td></tr>
    <tr><td>12</td><td>119.79</td><td>119.79</td><td>6.5631</td><td>6.5631</td><td>0.0277</td><td>0.0277</td><td>7.5143</td><td>7.5143</td><td>39.429</td><td>39.429</td></tr>
    <tr><td>13</td><td>120.69</td><td>120.69</td><td>6.7422</td><td>6.7422</td><td>0.0089</td><td>0.0089</td><td>3.8390</td><td>3.8390</td><td>36.699</td><td>36.699</td></tr>
    <tr><td>14</td><td>109.38</td><td>109.38</td><td>6.9032</td><td>6.9032</td><td>0.1080</td><td>0.1080</td><td>4.4791</td><td>4.4791</td><td>37.205</td><td>37.205</td></tr>
    <tr><td>15</td><td>117.57</td><td>117.57</td><td>6.8163</td><td>6.8163</td><td>0.1083</td><td>0.1083</td><td>1.8707</td><td>1.8707</td><td>34.693</td><td>34.693</td></tr>
    <tr><td>16</td><td>116.00</td><td>116.00</td><td>6.5560</td><td>6.5560</td><td>0.0337</td><td>0.0337</td><td>5.5114</td><td>5.5114</td><td>36.578</td><td>36.578</td></tr>
    <tr><td>17</td><td>120.04</td><td>120.04</td><td>6.8136</td><td>6.8136</td><td>0.0352</td><td>0.0352</td><td>1.1180</td><td>1.1180</td><td>36.513</td><td>36.513</td></tr>
    <tr><td>18</td><td>117.17</td><td>117.17</td><td>6.0568</td><td>6.0568</td><td>0.0052</td><td>0.0052</td><td>5.7569</td><td>5.7569</td><td>36.708</td><td>36.708</td></tr>
    <tr><td>19</td><td>115.69</td><td>115.69</td><td>6.7876</td><td>6.7876</td><td>0.0302</td><td>0.0302</td><td>3.3667</td><td>3.3667</td><td>36.601</td><td>36.601</td></tr>
    <tr><td>20</td><td>117.61</td><td>117.61</td><td>6.2195</td><td>6.2195</td><td>0.0345</td><td>0.0345</td><td>4.9774</td><td>4.9774</td><td>36.867</td><td>36.867</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Ranges.** The printed X1 values run from 109.03 to 120.69 and X2 from 6.0568 to 6.9032,
   inside the recipe's ranges (108.9–121.3 and 6.03–6.98).
2. **The randn columns belong to the same program as the rand columns.** MATLAB's `randn`
   uses the same Mersenne Twister doubles as `rand`, usually one per value. `checks.py` locates
   each exported `randn` value in the stream: value 565 of a fresh `rng(9); randn` sequence
   starts at double 571, right after two `rand(285,1)` calls, and it is X3's row 1.
3. **X6, X7 and X8 follow three more blocks of `rand` draws in order.** Ranked, each column is
   in exactly the same order as a block of 20 draws from the same stream: draws 4869–4888 (X6),
   5154–5173 (X7) and 5439–5458 (X8), so Spearman's rho is 1.0000. The largest |rho| at any other
   of 19,979 offsets is 0.802, 0.814 and 0.802. The blocks are 285 draws apart, like X1 and X2.
   But no affine map fits them to the printed precision. The best straight-line fits miss by up
   to 0.00042, 0.00428 and 0.00079, against a half-step of 0.00005.
4. **Y is close to a linear function of the X columns.** A least-squares fit of Y on X1–X8
   gives R² = 0.9992, with a largest residual of 0.00086 (Y ranges 0.1113–0.1732). On X1, X2
   and X4–X7 alone, R² = 0.9992. For comparison, Y's largest |rho| with any block of 20 `rand`
   draws is 0.788, no higher than chance.

## Not explained

- **X6, X7 and X8.** They are a monotone, but not straight-line, function of the `rand` draws
  in check 3. Sorted by draw, the residuals change in steps, as a piecewise mapping (such as
  interpolation in a lookup table) would give. No indexed generator matches them (`screen/`).
- **Y.** No indexed generator reproduces it (`screen/`). It may be computed from the other
  columns, possibly with added noise. A linear formula reproduces it only to about 0.0009.
- **The 3,418 doubles** between the end of X5 (double 1450) and the start of X6's block (double
  4869). Other columns, the rows of Y or extra steps of the program could account for them.
- **285 draws per column.** The paper says Data 2 has 100 pipelines. The stream positions
  imply 285 draws per column, or 100 values and 185 other draws between columns.
- **Tables 1 and 3** (Data 1 and Data 3), and Tables 4–11, are not reproduced by any indexed
  generator, including MATLAB `randn`, in a rescreen of the whole article (`screen/article_rescreen/`).

## Open checks

- Compare Table 2 with the data table of reference 31, the 2023 China University of Petroleum
  (Beijing) dissertation on CNKI (author listed as "Ya.Z."). It is not open access and was not
  downloaded.
- The model results for Data 2 (Table 10: MAPE, RMSE, R²) need all 100 rows and the train/test
  split, so they could not be recomputed. The paper reports no summary statistics of Table 2's
  columns.
- Ask the authors how the Data 2 values were obtained, and whether rows 21–100 come from the
  same program.
- Run `replay.m` in MATLAB itself. It recomputes `randn` directly and checks the exported values.

## Technical notes

- **`rand`.** After `rng(9)`, MATLAB's `rand` is bit-identical to NumPy's
  `RandomState(9).random_sample()`, and to Octave's after loading `mt19937_seed9_state.txt`.
- **`randn`.** MATLAB's `randn` (a ziggurat transform) has no NumPy or Octave equivalent.
  `matlab_randn_seed9.csv` holds the first 1,500 values of `rng(9); randn(1500,1)`, exported
  from MATLAB R2026b (Update 1). `replay.py` and `replay.m` under Octave read X3–X5 from it, as
  values 565–849, 850–1134 and 1135–1419. Under MATLAB, `replay.m` calls `randn` and checks it
  against the file.
- **Why value 565.** Most `randn` values equal `(2u − 1) × W[layer]` for one double u, with the
  layer in the top 8 bits of its second 32-bit word; rejections use more doubles. Values 1–564
  use 570 doubles, so value 565 starts at double 571 (check 2). X4 starts at double 867 and X5
  at double 1157.
- **The kit's generator table.** The "Generator details" section below lists the screen's blocks:
  X1 and X2 from NumPy `rand`-equivalent draws, and X3–X5 as `matlab:normal` blocks whose draws are
  MATLAB's exported `randn` values (`rngdetect_replay_kit/matlab_*.txt`). Its note that normal
  draws are NumPy's polar method does not apply to those blocks. The kit's X3 block has only the
  11 rows (10–20) whose normal draw is positive and uses the rounded SD 0.02671; the
  `replay.py` above uses 0.026712 and `abs()` and covers all 20 rows.
- **The screen.** The original screen, without MATLAB `randn` streams in its index, matched X1
  and X2. A rescreen of the other columns (`screen/out/`) matched X4, X5 and X3 rows 10–20; it
  fits signed values, so the absolute values in rows 6 and 9 hid rows 1–9 of X3.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08). Columns X3–X5 were
  found on a rescreen with MATLAB `randn` streams on 2026-11-12 and are listed in the screen's
  2026-11-14 findings.
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'X4' | `matlab:normal`, seed 9, value = `3.31593 + 1.30808 * draw` | — | 849–868 | 20 of 20 |
| F1B2 | Table 2, column 'X5' | `matlab:normal`, seed 9, value = `37.1202 + 0.7547 * draw` | — | 1134–1153 | 20 of 20 |
| F1B3 | Table 2, column 'X3' | `matlab:normal`, seed 9, value = `0.04669 + 0.02671 * draw` | — | 573–583 | 11 of 11 |
| F2B1 | Table 2, column 'X1' | `np.random.seed(9)`, then `108.9 + 12.4 * np.random.random_sample(20)` | `rng(9)`, then `108.9 + 12.4 * rand(20, 1)` | 0–19 | 20 of 20 |
| F2B2 | Table 2, column 'X2' | `np.random.seed(9)`, then `6.03 + 0.95 * np.random.random_sample(305)` | `rng(9)`, then `6.03 + 0.95 * rand(305, 1)` | 285–304 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table2_overseas_pipelines.csv` | Table 2 as printed (all 20 rows, all columns) |
| `replay.py` | regenerates X1–X5 and writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same recipe in MATLAB; also runs in GNU Octave |
| `mt19937_seed9_state.txt` | `rng(9)` Mersenne Twister state for Octave |
| `matlab_randn_seed9.csv` | first 1,500 values of MATLAB `rng(9); randn(1500,1)` (R2026b) |
| `checks.py` | the supporting observations |
| `compare.csv` | published, generated and difference for every reproduced cell |
| `screen/` | `rngdetect screen` runs on the unmatched columns and the whole article |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), the exported `matlab_*.txt` draws, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "The authors wish to thank the Shaanxi Provincial Natural Science Foundation (2023-JC-YB-421) and the Xi’an Shiyou University Graduate Innovation Fund Program (YCX2413059) for financial support."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
