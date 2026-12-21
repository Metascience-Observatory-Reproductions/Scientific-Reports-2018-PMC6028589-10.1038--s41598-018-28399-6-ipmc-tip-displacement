"""Transcribe the published tables into CSV.

- Supplementary Tables 2-4 (trials 2-4, tip displacement in mm) from the supplementary PDF
  sources/41598_2018_28399_MOESM1_ESM.pdf, pages 6-8, as printed (PyMuPDF text).
- Table 3 (trial 1) and Table 4 (force, mN) from the article's JATS XML
  sources/10.1038--s41598-018-28399-6.xml.

Writes supplementary_tables_2_4.csv, table_3.csv and table_4.csv. The cell text is kept as
printed (the supplement drops trailing zeros, e.g. 0.211 for 0.2110).
"""

import csv
import re
from pathlib import Path

import fitz  # PyMuPDF

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
VOLTS = ["0 V", "0.5 V", "1.0 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V"]

# --- Supplementary Tables 2-4 ---------------------------------------------------------
doc = fitz.open(SRC / "41598_2018_28399_MOESM1_ESM.pdf")
rows = []
for page, trial in [(6, 2), (7, 3), (8, 4)]:
    text = doc[page - 1].get_text()
    assert f"Supplementary Table {trial}." in text
    toks = text.split()
    toks = toks[toks.index("d1"):]
    for r in range(10):
        assert toks[0] == f"d{r + 1}", toks[:3]
        rows.append([f"Supplementary Table {trial}", trial, f"d{r + 1}"] + toks[1:11])
        toks = toks[11:]
with open(HERE / "supplementary_tables_2_4.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["table", "trial", "experiment"] + VOLTS)
    w.writerows(rows)

# --- Tables 3 and 4 from the XML ------------------------------------------------------
xml = (SRC / "10.1038--s41598-018-28399-6.xml").read_text(encoding="utf-8")


def table_rows(label):
    m = re.search(r'<table-wrap id="' + label + r'".*?</table-wrap>', xml, re.S)
    out = []
    for tr in re.findall(r"<tr>(.*?)</tr>", m.group(0), re.S):
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        out.append(cells)
    return out


t3 = [r for r in table_rows("Tab3") if r and re.fullmatch(r"d\d+", r[0])]
assert len(t3) == 10 and all(len(r) == 11 for r in t3)
with open(HERE / "table_3.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["table", "trial", "experiment"] + VOLTS)
    for r in t3:
        w.writerow(["Table 3", 1, r[0]] + r[1:])

t4 = [r for r in table_rows("Tab4") if r and re.fullmatch(r"F\d+", r[0])]
assert len(t4) == 10 and all(len(r) == 10 for r in t4)
with open(HERE / "table_4.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["experiment", "0 V", "1 V", "1.5 V", "2.0 V", "2.5 V", "3.0 V", "3.5 V", "4.0 V", "4.5 V"])
    w.writerows(t4)

print(f"supplementary_tables_2_4.csv: {len(rows)} rows; table_3.csv: {len(t3)} rows; table_4.csv: {len(t4)} rows")
