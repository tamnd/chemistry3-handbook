"""F4, Chapter 4, fig:cpx-heaps. The conductivities of Werner and Miolati, from data/F4/werner-miolati-1894/extract."""

import csv
from collections import Counter

from _f4_tags import COUNT, MARK, PLUS

from chb.figlib import FULL, figure

FOLDER = "data/F4/werner-miolati-1894/extract/"
# The twenty salts of the lab, by the name in the paper.
LAB = ("Chloropurpureokobaltchlorid", "Platinimonodiamminchlorid", "Erstes Salz von Cossa", "Luteokobaltbromid", "Kaliumplatochlorid",
       "Croceokobaltchlorid", "Platodiamminchlorid", "Roseotriaminkobaltchlorid", "Diamminkobaltkaliumnitrit", "Xanthokobaltchlorid",
       "Platinidiamminchlorid", "Luteokobaltchlorid", "Zweites Salz von Cossa", "Flavokobaltchlorid", "Platomonodiamminchlorid",
       "Kaliumplatinchlorid", "Chloropurpureochromchlorid", "Isomeres Xanthokobaltchlorid", "Bromopurpureokobaltbromid",
       "Tetraminkarbonatokobaltbromid")


def rows(name):
    with open(FOLDER + name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


ALL = {r["name_in_the_paper"]: (int(r["ions_outside"]), float(r["mu"])) for r in rows("groups.csv")}
SALTS = [ALL[n] for n in LAB]
HEAP = {n: sorted(m for k, m in SALTS if k == n) for n in (1, 2, 3)}
assert Counter(k for k, _ in SALTS) == {1: 8, 2: 9, 3: 3}
assert [(h[0], h[-1]) for h in HEAP.values()] == [(96.75, 115.8), (228.9, 267.6), (383.8, 431.6)]
RUN = [(float(r["minutes"]), float(r["mu"])) for r in rows("first-hour.csv") if r["run"] == "2"]
LEVEL = {r["name_in_the_paper"]: float(r["mean"]) for r in rows("dilution.csv") if r["celsius"] == "1" and r["litres"] == "125"}
HUES = {1: MARK, 2: COUNT, 3: PLUS}


@figure("f4-04-werner-heaps", size=(FULL, 2.7), aspect="auto", panels=2, kind="graph",
        alt="(a) Dots on a line from 0 to 500 in three heaps: eight salts with one ion outside between 97 and 116, nine with two between "
            "229 and 268, three with three between 384 and 432. (b) The value of the salt that changes against the time in minutes: it "
            "starts at 90, a little above the level of potassium chloride at 78, passes the level of barium chloride at 132 in the second "
            "minute, and ends at 165 after 30 minutes, below the level of 212 for the salt with three chlorides.")
def werner_heaps(left, right):
    left.view(-62, 535, -0.75, 5.9)
    left.axes(0, 500, 0, 0.001, xlabel=r"\mu", ylabel="", xticks=(0, 100, 200, 300, 400, 500), yticks=(), origin=(0, 0), over=0.2)
    for n, heap in HEAP.items():
        placed = []
        for m in heap:
            level = 0
            while any(abs(m - a) < 12.5 and b == level for a, b in placed):
                level += 1
            placed.append((m, level))
            left.point((m, 0.35 + 0.42 * level), color=HUES[n], r=2.3)
        mid = (heap[0] + heap[-1]) / 2
        left.text((mid, 4.75), str(n), color=HUES[n], size="large")
        left.text((mid, 4.1), f"{heap[0]:.0f} to {heap[-1]:.0f}", color="muted")
    left.text((250, 5.5), "ions outside the bracket")
    right.view(-5.5, 41, -28, 240)
    for name, words, n in (("Kaliumchlorid", r"\mathrm{KCl}", 1), ("Baryumchlorid", r"\mathrm{BaCl_2}", 2),
                           ("Luteokobaltchlorid", r"\mathrm{[Co(NH_3)_6]Cl_3}", 3)):
        right.segment((0, LEVEL[name]), (30, LEVEL[name]), color=HUES[n], width=1.0, dash="dashed")
        right.label((30, LEVEL[name] - 11), words, pos="left", gap=0, color=HUES[n])
    right.axes(0, 30, 0, 220, xlabel=r"\text{min}", ylabel=r"\mu", xticks=(0, 5, 10, 20, 30), yticks=(50, 100, 150, 200), origin=(0, 0), over=0.2)
    right.path(RUN, color="ink", width=1.5)
    for p in RUN:
        right.point(p, color="ink", r=1.8)
