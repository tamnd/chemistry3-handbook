"""P1, Chapter 4, fig:nuc-lab-second-line. The roots of the weak line of ten metals as the paper of 1914 prints them, and the
place of manganese with the wavelength of the paper of 1913."""

import csv
from pathlib import Path

from _p1_04 import NEG, POS, root

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

TABLE = "data/P1/moseley-1914/extract/k-lines.csv"
EARLY = "data/P1/moseley-1914/extract/weights-1913.csv"
BETA = {int(r["N"]): float(r["beta_1e-8cm"]) for r in csv.DictReader(Path(TABLE).read_text().splitlines())
        if 20 <= int(r["N"]) <= 30}
FIRST = {int(r["N"]): float(r["beta_1e-8cm"]) for r in csv.DictReader(Path(EARLY).read_text().splitlines()) if r["beta_1e-8cm"]}
SIGN = {20: "Ca", 22: "Ti", 23: "V", 24: "Cr", 25: "Mn", 26: "Fe", 27: "Co", 28: "Ni", 29: "Cu", 30: "Zn"}
assert set(BETA) == set(SIGN) and BETA[25] == 1.818 and FIRST[25] == 1.918
assert all(abs(FIRST[z] - BETA[z]) < 0.0005 for z in BETA if z != 25)
assert f"{(root(BETA[24]) + root(BETA[26])) / 2:.2f}" == "12.50" and f"{root(BETA[25]):.2f}" == "12.84"


@figure("p1-04-lab-second-line", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="The root of the frequency of the weak line over the places 20 to 30. Nine points lie on one straight line from "
            "9.8 at calcium to 15.2 at zinc. The tenth, manganese at place 25, is at 12.84, well above the line. An empty "
            "ring on the line below it, at 12.50, marks where it stands with the wavelength of the table of 1913.")
def second_line(c):
    pl.plot_frame(c, 19, 31, 9, 16, x="", y="", xticks=tuple(range(20, 31, 2)), yticks=(10, 12, 14, 16))
    c.segment((20, root(BETA[20])), (30, root(BETA[30])), color="muted", width=0.8)
    for z, wave in BETA.items():
        odd = z == 25
        c.point((z, root(wave)), color=POS if odd else "ink", r=2.6 if odd else 2.1)
        c.text((z, root(wave)), SIGN[z], pos="above left", gap=3, color=POS if odd else "ink")
    ring = (25, root(FIRST[25]))
    c.point(ring, color=NEG, r=3.0)
    c.point(ring, color="white", r=1.9)
    c.text(ring, "with 191.8 pm", pos="below right", gap=4, color=NEG)
    c.text((19.3, 15.4), "root of the frequency, weak line", pos="right", gap=0)
    c.text((25, 9), "place in the row", pos="below", gap=15)
