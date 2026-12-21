"""Consistency checks for Khan et al. 2018 (Sci Rep 8:9909), Tables 3-4 and Supplementary Tables 2-4.

Prints numbered observations. Observations 1-2 and 6 use the seed-5489 stream (NumPy's legacy
RandomState, = MATLAB's rng('default')); the others need no generator.
"""

import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

HERE = Path(__file__).resolve().parent
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V"]
T3 = np.array([[float(r[v]) for v in VOLTS] for r in csv.DictReader(open(HERE / "table_3.csv"))])
sup = list(csv.DictReader(open(HERE / "supplementary_tables_2_4.csv")))
S = {t: np.array([[float(r[v]) for v in VOLTS] for r in sup if r["trial"] == str(t)]) for t in (2, 3, 4)}
t4rows = list(csv.DictReader(open(HERE / "table_4.csv")))
T4cols = [c for c in t4rows[0] if c != "experiment"]
T4 = np.array([[float(r[c]) for c in T4cols] for r in t4rows])
u = np.random.RandomState(5489).random_sample(40000)
START = {2: 7829, 3: 8120, 4: 8271}
GROUPS = {"0-0.5 V": range(0, 2), "1.0-3.5 V": range(2, 8), "4.0-4.5 V": range(8, 10)}

print("1. Every supplementary cell = Table 3 cell + b * draw, rounded to 4 decimals; feasible b per group")
print("   (all b for which every cell of the group rounds to the printed value; intercept 0):")
for t in (2, 3, 4):
    s = u[START[t] - 1]
    for g, cols in GROUPS.items():
        lo, hi = -np.inf, np.inf
        for c in cols:
            for r in range(10):
                x = u[START[t] + 10 * c + r]
                d = S[t][r, c] - T3[r, c]
                lo, hi = max(lo, (d - 5e-5) / x), min(hi, (d + 5e-5) / x)
        extra = f"; 0.2 * s = {0.2 * s:.7f} (s = draw {START[t] - 1} = {s:.7f}), inside: {lo <= 0.2 * s <= hi}" \
            if g == "4.0-4.5 V" else ""
        print(f"   trial {t}, {g}: {len(cols) * 10} cells, b in [{lo:.7f}, {hi:.7f}]{extra}")

print("2. Stream layout (0-based draw positions after seeding with 5489):")
prev_end = -1
for t in (2, 3, 4):
    print(f"   trial {t}: scale draw {START[t] - 1}, cells {START[t]}-{START[t] + 99} column by column; "
          f"{START[t] - 1 - prev_end - 1} unexplained draws before the scale draw")
    prev_end = START[t] + 99

print("3. Supplementary cells minus Table 3 cells:")
for t in (2, 3, 4):
    d = S[t] - T3
    print(f"   trial {t}: all 100 differences positive: {bool((d > 0).all())}; range {d.min():.4f} to {d.max():.4f} mm; "
          f"0 V column {S[t][:, 0].min():.4f}-{S[t][:, 0].max():.4f} mm (Table 3 prints 0 in all 10 rows)")

print("4. Means of the 10 experiments per voltage (mm):")
print("   voltage   " + "  ".join(f"{v:>6}" for v in VOLTS))
print("   Table 3   " + "  ".join(f"{m:6.2f}" for m in T3.mean(0)))
for t in (2, 3, 4):
    print(f"   trial {t}   " + "  ".join(f"{m:6.2f}" for m in S[t].mean(0)))

print("5. Table 4 summary rows ('Operating voltage 4.5 V', 'Mean 10.2334 mN', 'Standard deviation 0.0648'):")
c45 = T4[:, T4cols.index("4.5 V")]
print(f"   mean of F1-F10 at 4.5 V = {c45.mean():.6f}; SD = {c45.std(ddof=1):.4f} (n-1) / {c45.std(ddof=0):.4f} (n); "
      f"SD of the 10 values / sqrt(10) = {c45.std(ddof=1) / np.sqrt(10):.4f}")

print("6. Table 3 and Table 4 columns against the seed-5489 stream (first 40,000 draws, any offset, any affine map):")
W = sliding_window_view(u, 10)
Wc = W - W.mean(1, keepdims=True)
for name, M, cols, tol, unit in [("Table 3", T3, VOLTS, 0.05, "mm"), ("Table 4", T4, T4cols, 5e-5, "mN")]:
    worst = []
    for j, cname in enumerate(cols):
        v = M[:, j]
        if np.ptp(v) == 0:
            continue
        vc = v - v.mean()
        b = (Wc @ vc) / (Wc ** 2).sum(1)
        res = np.abs(vc[None] - b[:, None] * Wc).max(1)
        worst.append((cname, res.min()))
    print(f"   {name}: smallest max residual per column " + ", ".join(f"{c} {r:.3f}" for c, r in worst)
          + f" {unit} (a match needs <= {tol}); none fits")

print("7. Figure 15 compared with the tables (figure_comparison.csv, written by make_overlays.py; ±0.15 mm):")
fc = list(csv.DictReader(open(HERE / "figure_comparison.csv")))
for series in dict.fromkeys(r["series"] for r in fc):
    rr = [r for r in fc if r["series"] == series and r["agrees"] != ""]
    diffs = [float(r["diff_mm"]) for r in rr]
    print(f"   {series} vs '{rr[0]['paired_curve']}': {sum(int(r['agrees']) for r in rr)} of {len(rr)} voltages agree; "
          f"table mean - curve from {min(diffs):+.2f} to {max(diffs):+.2f} mm")
fwd = {r["voltage"]: float(r["curve_read_mm"]) for r in fc if r["series"].startswith("Table 3") and r["curve_read_mm"]}
for series in [s for s in dict.fromkeys(r["series"] for r in fc) if s.startswith("Supp")]:
    rr = [r for r in fc if r["series"] == series and r["curve_read_mm"] and r["voltage"] in fwd
          and r["voltage"] not in ("4.0 V", "4.5 V")]
    off = [float(r["curve_read_mm"]) - fwd[r["voltage"]] for r in rr]
    print(f"   curve '{rr[0]['paired_curve']}' minus 'Forward behavior' at 0-3.5 V: {min(off):+.2f} to {max(off):+.2f} mm")
