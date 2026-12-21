"""Regenerate Supplementary Tables 2-4 (trials 2-4) of Khan et al. 2018 and compare every cell.

Every cell = the same cell of the paper's Table 3 (trial 1) + b * u, where u is one draw of
the Mersenne Twister seeded with 5489 (MATLAB's default stream, identical to NumPy's legacy
RandomState(5489).random_sample()), drawn column by column, and the sum is rounded to 4
decimals. Each trial uses three multipliers b: one for the 0 V and 0.5 V columns, one for
1.0-3.5 V, and one for 4.0-4.5 V, which is 0.2 times the draw just before the trial's block.

Writes compare.csv and exits non-zero unless all 300 cells are reproduced.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V"]

# Per trial: stream position of the scale draw s (the block starts at the next draw),
# multiplier for 0-0.5 V, multiplier for 1.0-3.5 V. The 4.0-4.5 V multiplier is 0.2 * s.
TRIALS = {
    2: dict(scale_pos=7828, b_low=0.744505, b_mid=4.0123),
    3: dict(scale_pos=8119, b_low=0.77336, b_mid=4.019619),
    4: dict(scale_pos=8270, b_low=0.78438, b_mid=4.05806),
}

u = np.random.RandomState(5489).random_sample(8371)   # MATLAB: rng('default'); rand

t3 = {r["experiment"]: r for r in csv.DictReader(open(HERE / "table_3.csv"))}
pub = list(csv.DictReader(open(HERE / "supplementary_tables_2_4.csv")))

out, n_ok, n = [], 0, 0
per_trial = {}
for row in pub:
    trial, exp = int(row["trial"]), row["experiment"]
    r = int(exp[1:]) - 1
    p = TRIALS[trial]
    s = u[p["scale_pos"]]
    for c, v in enumerate(VOLTS):
        b = p["b_low"] if c < 2 else (p["b_mid"] if c < 8 else 0.2 * s)
        pos = p["scale_pos"] + 1 + 10 * c + r          # column-major, as MATLAB's rand(10,10)
        base = float(t3[exp][v])
        gen = base + b * u[pos]
        published = float(row[v])
        ok = round(gen, 4) == published and abs(published - gen) <= 5e-5
        n += 1
        n_ok += ok
        per_trial.setdefault(trial, [0, 0])
        per_trial[trial][0] += ok
        per_trial[trial][1] += 1
        d = published - gen
        out.append({
            "table": row["table"], "experiment": exp, "voltage": v, "stream_position": pos,
            "table_3_value": t3[exp][v], "multiplier": repr(float(b)), "draw": repr(float(u[pos])),
            "published": row[v], "generated": repr(float(gen)),
            "diff": "0" if d == 0 else f"{d:.2e}",
        })

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for t, (k, m) in per_trial.items():
    p = TRIALS[t]
    print(f"Supplementary Table {t} (trial {t}): draws {p['scale_pos'] + 1}-{p['scale_pos'] + 100}, "
          f"multipliers {p['b_low']}, {p['b_mid']}, 0.2*{u[p['scale_pos']]:.6f}: {k} of {m} cells reproduced")
print(f"largest |published - generated|: {max(abs(float(o['diff'])) for o in out):.2e} (half a printed step is 5e-05)")
print(f"{n_ok} of {n} published cells reproduced to the printed 4 decimals.")
sys.exit(0 if n_ok == n else 1)
