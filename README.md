# Reproducing data in "Development, Characterization and Electromechanical Actuation Behavior of Ionic Polymer Metal Composite Actuator based on Sulfonated Poly(1,4-phenylene ether-ether-sulfone)/Carbon Nanotubes" with a random number generator

**Summary**

- All **300 cells** of Supplementary Tables 2, 3 and 4 (tip displacement in mm for "trial 2", "trial 3" and "trial 4", 10 experiments × 10 voltages each) are reproduced to the printed 4 decimals.
- The recipe: each cell is the **same cell of the paper's Table 3** ("trial 1") plus a multiple of one uniform draw from MATLAB's default random stream (Mersenne Twister, seed 5489), drawn column by column, 100 draws per table, one program in order.
- The paper presents the tables as measurements: "we have conducted experiments 4 × 10 (40) times as given in supplementary data (Supplementary Tables 2 to 4)" (Results and Discussion, Electromechanical characterization). It does not say that any values were simulated.
- Every supplementary cell is larger than its Table 3 cell (300 of 300). Table 3 prints 0 in every row at 0 V, while the supplementary trials print 0.0296–0.6406 mm there.
- Figure 15, which the text says plots the four trials, shows Table 3's means as "Forward behavior" (9 of 9 readable voltages within ±0.15 mm), but its three other trial curves do not follow the supplementary tables' means (4 of 26 readable points within ±0.15 mm of the paired curve, the others up to 2.43 mm away).

## Paper

Ajahar Khan, Ravi Kant Jain, Priyabrata Banerjee, Bhaskar Ghosh, Inamuddin, Abdullah M. Asiri. "Development, Characterization and Electromechanical Actuation Behavior of Ionic Polymer Metal Composite Actuator based on Sulfonated Poly(1,4-phenylene ether-ether-sulfone)/Carbon Nanotubes." *Scientific Reports* 8, 9909 (2018). [doi:10.1038/s41598-018-28399-6](https://doi.org/10.1038/s41598-018-28399-6) · [Europe PMC](https://europepmc.org/article/PMC/PMC6028589)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the paper's Supplementary Information, `41598_2018_28399_MOESM1_ESM.pdf` (on the article page [doi:10.1038/s41598-018-28399-6](https://doi.org/10.1038/s41598-018-28399-6), under "Supplementary information", or [direct link](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-018-28399-6/MediaObjects/41598_2018_28399_MOESM1_ESM.pdf)). Supplementary Table 2 is on page 6, Table 3 on page 7 and Table 4 on page 8: rows d1–d10, columns 0 V to 4.5 V, all 100 cells of each. The recipe also uses the article's own Table 3 (Results and Discussion, "Deflection data of SPEES-SWNT-Pt IPMC membrane at different applied voltages"). `supplementary_tables_2_4.csv` in this repository is a transcription of the three supplementary tables and `table_3.csv` of Table 3 (`table_4.csv`: the article's Table 4), so you can check them against the originals.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2018-PMC6028589-10.1038--s41598-018-28399-6-ipmc-tip-displacement.git
   cd Scientific-Reports-2018-PMC6028589-10.1038--s41598-018-28399-6-ipmc-tip-displacement
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions; `RandomState(5489).random_sample()` gives the same numbers as `rand` in a fresh MATLAB session. `replay.m` runs in MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table 2 (trial 2): draws 7829-7928, multipliers 0.744505, 4.0123, 0.2*0.592343: 100 of 100 cells reproduced
   Supplementary Table 3 (trial 3): draws 8120-8219, multipliers 0.77336, 4.019619, 0.2*0.712827: 100 of 100 cells reproduced
   Supplementary Table 4 (trial 4): draws 8271-8370, multipliers 0.78438, 4.05806, 0.2*0.661577: 100 of 100 cells reproduced
   largest |published - generated|: 4.94e-05 (half a printed step is 5e-05)
   300 of 300 published cells reproduced to the printed 4 decimals.
   ```
   Success is the last line `300 of 300 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   u = np.random.RandomState(5489).random_sample(8371)   # = MATLAB rng('default'); rand
   s = u[7828]                                            # trial 2 scale draw
   print(round(0.0 + 0.744505 * u[7829], 4))              # Suppl. Table 2, d1, 0 V
   print(round(0.0 + 0.744505 * u[7830], 4))              # Suppl. Table 2, d2, 0 V
   print(round(2.5 + 4.0123 * u[7849], 4))                # Suppl. Table 2, d1, 1.0 V
   print(round(16.0 + 0.2 * s * u[7919], 4))              # Suppl. Table 2, d1, 4.5 V
   print(round(16.0 + 0.2 * u[8270] * u[8370], 4))        # Suppl. Table 4, d10, 4.5 V
   ```
   It prints `0.4254`, `0.4585`, `6.0443`, `16.0373`, `16.0816`. The constants 0, 2.5 and 16.0 are the Table 3 cells of the same row and column.

   | printed | published cell |
   |---|---|
   | 0.4254 | Supplementary Table 2, d1, 0 V |
   | 0.4585 | Supplementary Table 2, d2, 0 V |
   | 6.0443 | Supplementary Table 2, d1, 1.0 V |
   | 16.0373 | Supplementary Table 2, d1, 4.5 V |
   | 16.0816 | Supplementary Table 4, d10, 4.5 V |
6. **The other language.**
   ```
   octave --no-gui replay.m
   ```
   Its last line is `300 of 300 published cells reproduced in MATLAB/Octave.`

## Tables

- **Table 3** (Results and Discussion, Electromechanical characterization), "Deflection data of SPEES-SWNT-Pt IPMC membrane at different applied voltages": rows d1–d10, deflection in mm at 0–4.5 V, one decimal, 0 in every row at 0 V. The text: "The deflection values for the first trial are provided in Table 3."
- **Supplementary Tables 2–4**, "Experimental tip displacement data of SPEES-SWNT-Pt IPMC membrane for trial 2." (and "for trial 3.", "for trial 4."): the same layout, four decimals.
- What the paper says the values are (Results and Discussion, Electromechanical characterization): "To check the performance of SPEES-SWNT-Pt IPMC membrane, we have conducted experiments 4 × 10 (40) times as given in supplementary data (Supplementary Tables 2 to 4). The deflection values for the first trial are provided in Table 3. The average value of each 10 experiments was taken as one trial to observe the hysteresis behaviors at multiple repeat (40 times). Moreover, four trials were plotted as shown in Fig. 15."
- How the deflections were measured (Experimental, Characterizations): "The successive steps of bending response at 0–4.5 V DC and overtime at 4.5 V were analyzed using a laser displacement sensor (model: OADM 20S4460/S14F; Baumer Electronic, Germany)."
- The article has no data availability statement. Its text has no mention of simulation, random numbers or a seed.

## Finding

All 300 cells of Supplementary Tables 2–4 are reproduced by this MATLAB program (it also runs in GNU Octave, where `rng('default')` starts a different stream; `replay.m` loads MATLAB's state instead):

```matlab
rng('default')                       % MATLAB's start-up stream: Mersenne Twister, seed 5489

% Table 3 of the paper ("trial 1"): rows d1-d10; columns 0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5 V
T3 = [0 0.6 2.5 6.0 8.0 10.5 12.6 14.9 15.5 16.0
      0 0.7 2.6 6.0 8.2 10.2 12.4 14.2 16.0 16.3
      0 0.5 1.9 5.8 8.5 10.6 12.6 14.0 15.4 16.2
      0 0.8 2.0 5.5 7.8 10.1 12.7 13.8 15.7 16.1
      0 0.7 2.1 5.8 7.6 10.9 12.1 14.5 15.8 15.8
      0 0.9 1.8 5.4 7.4 10.0 12.9 14.3 15.4 15.9
      0 0.4 1.9 5.8 7.6 10.3 12.4 14.7 15.9 16.0
      0 0.6 1.8 5.8 7.5 10.0 12.2 14.6 15.2 16.1
      0 0.7 2.2 5.5 7.3 10.2 12.0 14.0 15.4 16.2
      0 0.5 2.1 5.8 7.8 10.0 12.0 13.9 15.8 16.0];

rand(1, 7828);                       % draws 0-7827: not used by these tables

% Supplementary Table 2 ("trial 2")
s = rand;                            % draw 7828
B = [0.744505 0.744505 4.0123 4.0123 4.0123 4.0123 4.0123 4.0123 0.2*s 0.2*s];
trial2 = round((T3 + rand(10, 10) .* B) * 1e4) / 1e4;   % draws 7829-7928, column by column

rand(1, 190);                        % draws 7929-8118: not used by these tables

% Supplementary Table 3 ("trial 3")
s = rand;                            % draw 8119
B = [0.77336 0.77336 4.019619 4.019619 4.019619 4.019619 4.019619 4.019619 0.2*s 0.2*s];
trial3 = round((T3 + rand(10, 10) .* B) * 1e4) / 1e4;   % draws 8120-8219

rand(1, 50);                         % draws 8220-8269: not used by these tables

% Supplementary Table 4 ("trial 4")
s = rand;                            % draw 8270
B = [0.78438 0.78438 4.05806 4.05806 4.05806 4.05806 4.05806 4.05806 0.2*s 0.2*s];
trial4 = round((T3 + rand(10, 10) .* B) * 1e4) / 1e4;   % draws 8271-8370
```

- **Base values.** Every supplementary cell starts from the Table 3 cell in the same row and column, and a non-negative amount is added. So each "trial" is Table 3 shifted upwards, cell by cell, by a uniform amount between 0 and a multiplier `b`: about 0.74–0.78 mm at 0–0.5 V, 4.01–4.06 mm at 1.0–3.5 V and 0.12–0.14 mm at 4.0–4.5 V.
- **Ranges.** Each table has three multipliers: one for the 0 V and 0.5 V columns, one for 1.0–3.5 V and one for 4.0–4.5 V. The 4.0–4.5 V multiplier is 0.2 times the draw made just before the table's 100 draws (`s` above). The other two multipliers (0.744505 and 4.0123 for trial 2, 0.77336 and 4.019619 for trial 3, 0.78438 and 4.05806 for trial 4) are the shortest numbers inside the ranges the printed digits allow (`checks.py`, observation 1); how they were chosen is not known.
- **Stream positions.** `rand(10, 10)` fills a 10 × 10 matrix column by column, so the 0 V column takes the first 10 draws of each block, the 0.5 V column the next 10, and so on. The blocks are draws 7829–7928, 8120–8219 and 8271–8370 of one stream, in table order.
- **Rounding.** The sums are rounded to 4 decimals. The supplement drops trailing zeros (0.211 for 0.2110).
- The paper does not say that any of these values were simulated.

To run the program and compare it with the paper, see "How to reproduce" above.

## Published vs generated values

Rows d1, d2 and d10 of each supplementary table at 0, 0.5, 1.0 and 4.5 V. "Generated" is the program's output rounded to the printed 4 decimals; `compare.csv` has all 300 cells with the unrounded value and the difference.

<table>
  <thead>
    <tr><th rowspan="2">Table</th><th rowspan="2">Row</th><th colspan="2">0 V</th><th colspan="2">0.5 V</th><th colspan="2">1.0 V</th><th colspan="2">4.5 V</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>Supplementary Table 2</td><td>d1</td><td align="right">0.4254</td><td align="right">0.4254</td><td align="right">1.3229</td><td align="right">1.3229</td><td align="right">6.0443</td><td align="right">6.0443</td><td align="right">16.0373</td><td align="right">16.0373</td></tr>
    <tr><td>Supplementary Table 2</td><td>d2</td><td align="right">0.4585</td><td align="right">0.4585</td><td align="right">1.0145</td><td align="right">1.0145</td><td align="right">3.9387</td><td align="right">3.9387</td><td align="right">16.3267</td><td align="right">16.3267</td></tr>
    <tr><td>Supplementary Table 2</td><td>d10</td><td align="right">0.6179</td><td align="right">0.6179</td><td align="right">0.7506</td><td align="right">0.7506</td><td align="right">4.6533</td><td align="right">4.6533</td><td align="right">16.0729</td><td align="right">16.0729</td></tr>
    <tr><td>Supplementary Table 3</td><td>d1</td><td align="right">0.6385</td><td align="right">0.6385</td><td align="right">1.2247</td><td align="right">1.2247</td><td align="right">6.0874</td><td align="right">6.0874</td><td align="right">16.0426</td><td align="right">16.0426</td></tr>
    <tr><td>Supplementary Table 3</td><td>d2</td><td align="right">0.5284</td><td align="right">0.5284</td><td align="right">0.9746</td><td align="right">0.9746</td><td align="right">5.9491</td><td align="right">5.9491</td><td align="right">16.3765</td><td align="right">16.3765</td></tr>
    <tr><td>Supplementary Table 3</td><td>d10</td><td align="right">0.4081</td><td align="right">0.4081</td><td align="right">0.5054</td><td align="right">0.5054</td><td align="right">2.4751</td><td align="right">2.4751</td><td align="right">16.1159</td><td align="right">16.1159</td></tr>
    <tr><td>Supplementary Table 4</td><td>d1</td><td align="right">0.2699</td><td align="right">0.2699</td><td align="right">1.3382</td><td align="right">1.3382</td><td align="right">6.3596</td><td align="right">6.3596</td><td align="right">16.1303</td><td align="right">16.1303</td></tr>
    <tr><td>Supplementary Table 4</td><td>d2</td><td align="right">0.1008</td><td align="right">0.1008</td><td align="right">0.8031</td><td align="right">0.8031</td><td align="right">5.1899</td><td align="right">5.1899</td><td align="right">16.4046</td><td align="right">16.4046</td></tr>
    <tr><td>Supplementary Table 4</td><td>d10</td><td align="right">0.604</td><td align="right">0.6040</td><td align="right">1.2774</td><td align="right">1.2774</td><td align="right">5.3452</td><td align="right">5.3452</td><td align="right">16.0816</td><td align="right">16.0816</td></tr>
  </tbody>
</table>

## Figure 15 compared with the supplementary tables

The text says "four trials were plotted as shown in Fig. 15" and that "the average value of deflections at different voltage was plotted". Figure 15 is a raster image in the article PDF with five curves from −4.5 to 4.5 V. `make_overlays.py` recomputes each table's mean per voltage and reads each curve's height at 0–4.5 V off the image, using the figure's labelled grid lines (−4 and 4 V, 15 and −15 mm; 1 pixel = 0.05 mm). It pairs the tables with the curves in legend order. The curves cannot be read where their markers overlap (4.0–4.5 V).

| table (mean of 10 experiments) | paired curve | voltages read | within ±0.15 mm | table mean − curve |
|---|---|---|---|---|
| Table 3 (trial 1) | Forward behavior | 9 | 9 | +0.00 to +0.05 mm |
| Supplementary Table 2 (trial 2) | Trial 1 | 8 | 2 | −0.11 to +2.43 mm |
| Supplementary Table 3 (trial 3) | Trial 2 | 9 | 0 | −0.55 to +1.86 mm |
| Supplementary Table 4 (trial 4) | Trail 3 | 9 | 2 | −0.73 to +1.23 mm |

- **"Forward behavior"** plots Table 3's means at every readable voltage.
- **"Trial 1", "Trial 2" and "Trail 3"** run parallel to "Forward behavior", 0.48–0.51, 0.75–0.81 and 1.11–1.17 mm above it at 0–3.5 V (`checks.py`, observation 7). The supplementary tables' means do not follow them: at 1.0 V they are 4.20–4.44 mm against plotted 2.55–3.21 mm, at 3.5 V 16.30–16.56 mm against 14.75–15.40 mm, and at 4.0 V 15.66–15.69 mm, below the readable "Trial 2" and "Trail 3" points (16.24 and 16.06 mm) and within 0.08 mm of "Forward behavior". Pairing the tables with the curves in another order does not change this: at 1.0–3.5 V no table mean is within 0.15 mm of any plotted curve except trial 4 at 2.0 and 2.5 V.

## Figure overlays

Left: the figure as published. Right: open blue circles are Table 3's means; open red markers are the means of Supplementary Tables 2–4, whose cells `replay.py` reproduces, drawn at the figure's own axis calibration.

![Fig. 15: published, and with the Table 3 and Supplementary Tables 2-4 values drawn on top](overlays/figure_15_overlay.png)

Fig. 15 of Khan et al. 2018 (CC BY 4.0), with the Table 3 and Supplementary Tables 2–4 values drawn on top.

## Supporting observations (`python checks.py`)

1. **Multipliers.** With the Table 3 cell as the base and no other offset, each group of cells allows only a narrow range of multipliers (for example 4.0122976–4.0123009 for the 60 cells at 1.0–3.5 V of trial 2). In all three tables, 0.2 × the draw before the block (0.1184685, 0.1425654, 0.1323154) lies inside the range for the 4.0–4.5 V columns.
2. **Stream layout.** The three blocks of 100 draws come in table order. Before them come 7,828 draws, then 190 and 50 draws between blocks, that no table of the paper uses (see "Not explained").
3. **Every trial lies above trial 1.** All 300 supplementary cells exceed their Table 3 cell (by 0.0001–3.9925 mm). At 0 V, Table 3 prints 0 in all 10 rows; the supplementary trials print 0.0296–0.6179 (trial 2), 0.1461–0.6406 (trial 3) and 0.1008–0.6316 mm (trial 4).
4. **Means per voltage.** The trial means at 1.0 V are 4.34, 4.44 and 4.20 mm, about twice Table 3's 2.09 mm. At 3.5 V (16.30–16.56 mm) they are higher than at 4.0 V (15.66–15.69 mm) in all three tables; Table 3 rises from 14.29 to 15.61 mm.
5. **Table 4 summary.** The force table reports "Mean 10.2334 mN" and "Standard deviation 0.0648" at 4.5 V. The mean of F1–F10 at 4.5 V is 10.233454, as printed. Their SD is 0.1477 (n − 1) or 0.1401 (n), not 0.0648; the standard error (0.0467) does not match either.
6. **Tables 3 and 4 are not from this stream.** No column of Table 3 (one decimal) or Table 4 (four decimals) fits an affine map of 10 consecutive draws anywhere in the first 40,000 draws of the seed-5489 stream. The `rngdetect` screen of both tables (1,104 seeds × 24 generator families) found nothing either (`screen/`).
7. **Figure 15** (from `figure_comparison.csv`): see the table above.

## Not explained

- **The two multipliers per table** for 0–0.5 V and 1.0–3.5 V. They are fitted to the printed digits; no relation to the stream (a draw at the same relative position in each table, alone or as `a + c × draw`) was found.
- **Draws 0–7827, 7929–8118 and 8220–8269.** No value in the paper's tables is reproduced from them. They may have been used for other work in the same MATLAB session.
- **Tables 3 and 4 and the other figures.** They are not reproduced by any generator tested. Figure 15's "Trial 1", "Trial 2", "Trail 3" and "Compensated with PID controller" curves and its negative-voltage half are not explained by any table in the paper.
- **The standard deviation in Table 4** (0.0648) does not equal the SD of the ten 4.5 V values (observation 5).

## Open checks

- Figures 16 (bending over time) and 17 (normal distribution curve) are raster images and were not compared with any table.
- No earlier version (thesis, preprint or conference paper) of these tables was searched for.
- Ask the authors for the laser displacement sensor's recordings of the four trials.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- MATLAB's `rand` in a fresh session (or after `rng('default')`) is MT19937 seeded with 5489, returning 53-bit doubles; NumPy's `RandomState(5489).random_sample()` returns the same doubles in the same order. Position *k* is the (*k*+1)-th `rand` value after seeding.
- GNU Octave's own `rng('default')` gives a different stream; `replay.m` loads the MATLAB state from `mt19937_seed5489_state.txt` (624 state words of `RandomState(5489)`, then the position `1`).
- The `rngdetect` screen flagged only the 0 V columns, because a column whose values are Table 3 plus noise is not an affine map of the draws unless the base is constant. Subtracting Table 3 makes every column one.
- The kit in "Generator details" below fits each flagged 0 V column on its own (for example `0.0001 + 0.7444 × u`, printed as floor). Those per-column fits reproduce the same 30 cells. The recipe in "Finding" (Table 3 cell + `b × u`, rounded) is the one that also fits the other 270 cells.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Supplementary Table 2, 0 V column (supplementary PDF page 6) | `np.random.seed(5489)`, then `0.0001 + 0.7444 * np.random.random_sample(7839)` | `rng('default')`, then `0.0001 + 0.7444 * rand(7839, 1)` | 7829–7838 | 10 of 10 |
| F2B1 | Supplementary Table 3, 0 V column (supplementary PDF page 7) | `np.random.seed(5489)`, then `2e-05 + 0.77334 * np.random.random_sample(8130)` | `rng('default')`, then `2e-05 + 0.77334 * rand(8130, 1)` | 8120–8129 | 10 of 10 |
| F3B1 | Supplementary Table 4, 0 V column (supplementary PDF page 8) | `np.random.seed(5489)`, then `0.0001 + 0.7843 * np.random.random_sample(8281)` | `rng('default')`, then `0.0001 + 0.7843 * rand(8281, 1)` | 8271–8280 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `supplementary_tables_2_4.csv` | Supplementary Tables 2–4 as printed (trial, row d1–d10, 0–4.5 V) |
| `table_3.csv`, `table_4.csv` | the article's Tables 3 (deflection, trial 1) and 4 (force) |
| `transcribe_tables.py` | writes the three CSVs from the supplementary PDF and the article XML in `sources/` |
| `replay.py` | regenerates the 300 supplementary cells with NumPy and compares every cell; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `compare.csv` | table, row, voltage, stream position, Table 3 base, multiplier, draw, published, generated, diff |
| `checks.py` | observations 1–7 |
| `make_overlays.py` | reads Figure 15 from the article PDF, writes `figure_comparison.csv` and `overlays/figure_15_overlay.png` |
| `fetch_sources.py` | downloads the published PDF that the figure scripts read into `sources/` (public PMC Open Access copy, SHA-256 checked); the scripts call it themselves |
| `figure_comparison.csv` | per table and voltage: table mean, curve height read from Figure 15, difference |
| `overlays/figure_15_overlay.png` | Figure 15 as published and with the tables' means drawn on top |
| `screen/` | `rngdetect screen` output for Tables 3 and 4 |
| `sources/` | the article PDF and XML and the supplementary PDF; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
python make_overlays.py   # first downloads what it reads into sources/ (fetch_sources.py)
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by the Science and Engineering Research Board (SERB), Department of Science & Technology, Government of India under the research scheme National Post-Doctoral Fellowship awarded to Dr. Ajahar Khan, Project Number: PDF/2016/002680."
