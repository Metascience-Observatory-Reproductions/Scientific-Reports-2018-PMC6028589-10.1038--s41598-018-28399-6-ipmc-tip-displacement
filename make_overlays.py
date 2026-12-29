"""Draw the tables' trial means on the published Figure 15 and compare them with its curves.

Figure 15 ("Deflection behaviour of SPEES-SWNT-Pt-based IPMC for hysteresis analysis") is a
raster image in the article PDF (sources/10.1038--s41598-018-28399-6.pdf, page 12). It plots
five curves from -4.5 to 4.5 V: "Forward behavior" (red), "Trial 1" (magenta), "Trial 2"
(green), "Trail 3" (blue) and "Compensated with PID controller" (black, dotted).

For the positive voltages of the tables (0-4.5 V) this script
- recomputes the mean of the 10 experiments per voltage for Table 3 (trial 1) and for
  Supplementary Tables 2-4 (trials 2-4; every cell reproduced by replay.py);
- reads each coloured curve's height at each voltage from the image (median row of the
  pixels of that colour within 2 pixels of the voltage's column);
- writes figure_comparison.csv and overlays/figure_15_overlay.png.

Axis calibration comes only from the figure's own labelled grid lines (pixel positions in the
1000 x 738 embedded image, measured as the columns/rows of the grey grid lines):
"""

import csv
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s41598-018-28399-6.pdf"
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V"]
V = np.array([0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])

# --- calibration: labelled grid lines of the embedded image (pixels) --------------------
X_TICK_A, X_PX_A = -4.0, 119     # grid line labelled "-4"
X_TICK_B, X_PX_B = 4.0, 940      # grid line labelled "4"
Y_TICK_A, Y_PX_A = 15.0, 65      # grid line labelled "15"
Y_TICK_B, Y_PX_B = -15.0, 658    # grid line labelled "-15"
CHECK_TICKS = False              # True draws calibration marks at the labelled ticks
TOL_MM = 0.15                    # agreement tolerance; 1 pixel = 0.05 mm


def x_px(v):
    return X_PX_A + (np.asarray(v) - X_TICK_A) * (X_PX_B - X_PX_A) / (X_TICK_B - X_TICK_A)


def y_px(mm):
    return Y_PX_A + (np.asarray(mm) - Y_TICK_A) * (Y_PX_B - Y_PX_A) / (Y_TICK_B - Y_TICK_A)


def mm_of(py):
    return Y_TICK_A + (py - Y_PX_A) * (Y_TICK_B - Y_TICK_A) / (Y_PX_B - Y_PX_A)


# --- the figure -------------------------------------------------------------------------
doc = fitz.open(PDF)
page = doc[11]
assert "Figure 15." in page.get_text()
xref = [im[0] for im in page.get_images() if (im[2], im[3]) == (1000, 738)][0]
pix = fitz.Pixmap(doc, xref)
img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]

# --- the tables' means --------------------------------------------------------------------
t3 = list(csv.DictReader(open(HERE / "table_3.csv")))
sup = list(csv.DictReader(open(HERE / "supplementary_tables_2_4.csv")))
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv")))
reproduced = {(r["table"], r["experiment"], r["voltage"]) for r in cmp_rows
              if abs(float(r["published"]) - float(r["generated"])) <= 5e-5}
means = {"Table 3 (trial 1)": np.array([np.mean([float(r[v]) for r in t3]) for v in VOLTS])}
n_rep = {}
for t in (2, 3, 4):
    rows = [r for r in sup if r["trial"] == str(t)]
    means[f"Supplementary Table {t} (trial {t})"] = np.array([np.mean([float(r[v]) for r in rows]) for v in VOLTS])
    n_rep[t] = sum((r["table"], r["experiment"], v) in reproduced for r in rows for v in VOLTS)

# --- read the published curves ------------------------------------------------------------
CURVES = {"Forward behavior": (255, 0, 0), "Trial 1": (255, 0, 255), "Trial 2": (0, 128, 0), "Trail 3": (0, 0, 255)}
PAIR = {"Table 3 (trial 1)": "Forward behavior", "Supplementary Table 2 (trial 2)": "Trial 1",
        "Supplementary Table 3 (trial 3)": "Trial 2", "Supplementary Table 4 (trial 4)": "Trail 3"}
read = {}
for name, rgb in CURVES.items():
    vals = []
    for v in V:
        x = int(round(float(x_px(v))))
        win = img[40:500, max(x - 2, 0):x + 3].astype(int)    # rows above the legend box
        ys, _ = np.nonzero(np.abs(win - np.array(rgb)).sum(2) < 120)
        vals.append(float(mm_of(np.median(ys) + 40)) if len(ys) else float("nan"))
    read[name] = np.array(vals)

out = []
for series, m in means.items():
    curve = PAIR[series]
    for v, mv, cv, allc in zip(VOLTS, m, read[curve], np.array([read[c] for c in CURVES]).T):
        nearest = min([(abs(mv - c), n) for n, c in zip(CURVES, allc) if c == c] or [(float("nan"), "")])
        out.append({"series": series, "voltage": v, "table_mean_mm": f"{mv:.4f}", "paired_curve": curve,
                    "curve_read_mm": "" if cv != cv else f"{cv:.2f}",
                    "diff_mm": "" if cv != cv else f"{mv - cv:+.2f}",
                    "agrees": "" if cv != cv else int(abs(mv - cv) <= TOL_MM),
                    "nearest_curve": nearest[1], "nearest_diff_mm": "" if nearest[0] != nearest[0] else f"{nearest[0]:.2f}"})
with open(HERE / "figure_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)


def count(series):
    rr = [o for o in out if o["series"] == series and o["agrees"] != ""]
    return sum(int(o["agrees"]) for o in rr), len(rr)


sup_ok = sum(count(s)[0] for s in means if s.startswith("Supp"))
sup_n = sum(count(s)[1] for s in means if s.startswith("Supp"))
any_rows = [o for o in out if o["series"].startswith("Supp") and o["nearest_diff_mm"] != ""]
any_ok = sum(float(o["nearest_diff_mm"]) <= TOL_MM for o in any_rows)
t3_ok, t3_n = count("Table 3 (trial 1)")

# --- overlay ------------------------------------------------------------------------------
h, w_ = img.shape[:2]
fig, axes = plt.subplots(1, 2, figsize=(2 * w_ / 100, h / 100 + 1.2), dpi=100)
for ax in axes:
    ax.imshow(img)
    ax.set_xlim(0, w_)
    ax.set_ylim(h, 0)
    ax.axis("off")
axes[0].set_title("Figure 15 as published", fontsize=13)
ax = axes[1]
ax.plot(x_px(V), y_px(means["Table 3 (trial 1)"]), "o", ms=11, mfc="none", mec="#1f4fff", mew=2.2,
        label=f"Table 3 (trial 1) mean, {t3_ok} of {t3_n} on 'Forward behavior'")
marks = {2: "s", 3: "D", 4: "^"}
for t in (2, 3, 4):
    s = f"Supplementary Table {t} (trial {t})"
    ax.plot(x_px(V), y_px(means[s]), marks[t], ms=10, mfc="none", mec="#e00000", mew=2.2,
            label=f"Suppl. Table {t} mean ({n_rep[t]} of 100 cells reproduced)")
ax.legend(loc="upper left", bbox_to_anchor=(0.085, 0.88), fontsize=10, framealpha=0.95)
ax.set_title(f"Fig. 15: Table 3 means lie on 'Forward behavior' ({t3_ok} of {t3_n}); supplementary trial means\n"
             f"lie on their paired trial curve at {sup_ok} of {sup_n} voltages (±{TOL_MM} mm)", fontsize=12)
fig.text(0.5, 0.01, "Right: means of the 10 experiments per voltage, recomputed from the tables, drawn at the "
         "figure's own axis calibration (grid lines -4/4 V and 15/-15 mm).", ha="center", fontsize=10)
if CHECK_TICKS:   # calibration check: a short mark at every labelled tick value
    for tv in range(-4, 5):
        ax.plot([x_px(tv)] * 2, [y_px(-16.5), y_px(-17.2)], "c-", lw=3)
    for tv in range(-15, 16, 5):
        ax.plot([x_px(-4.9), x_px(-4.6)], [y_px(tv)] * 2, "c-", lw=3)
fig.tight_layout(rect=(0, 0.03, 1, 0.98))
(HERE / "overlays").mkdir(exist_ok=True)
fig.savefig(HERE / "overlays" / "figure_15_overlay.png", dpi=100)
print(f"Table 3 means on 'Forward behavior': {t3_ok} of {t3_n} (±{TOL_MM} mm)")
print(f"Supplementary trial means on their paired curve: {sup_ok} of {sup_n}; on any coloured curve: {any_ok} of {len(any_rows)}")
print("wrote figure_comparison.csv and overlays/figure_15_overlay.png")
