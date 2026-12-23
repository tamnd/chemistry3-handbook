"""O1, Chapter 3, fig:whe-data-lab. The pKa against the count of halogen atoms, for ten acids of the data set and ethanoic acid."""

from _o1_03 import page, table_of, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
H = 3.3
ROWS = table_of("data/O1/acids-o1/extract/acids.csv")
INK = {"F": "#0F6868", "Cl": "#15803D", "Br": "#B45309", "I": "#86198F"}
NAME = {"F": "fluorine", "Cl": "chlorine", "Br": "bromine", "I": "iodine"}
PRE = ("", "di", "tri")
WORD = {"F": "fluoroethanoic acid", "Cl": "chloroethanoic acid", "Br": "bromoethanoic acid", "I": "iodoethanoic acid"}
ALL = {r["acid"]: float(r["pKa"]) for r in ROWS}
ZERO = round(ALL["ethanoic acid"], 2)
LINE = {h: [ZERO] + [round(ALL[p + WORD[h]], 2) for p in PRE if p + WORD[h] in ALL] for h in INK}
assert [len(v) for v in LINE.values()] == [4, 4, 4, 2] and sum(len(v) - 1 for v in LINE.values()) == 10
assert LINE["Br"][3] == 0.72 and LINE["Cl"] == [4.76, 2.87, 1.35, 0.51]
RULER = ZERO + 3 * (LINE["Cl"][1] - ZERO)
assert abs(RULER + 0.91) < 1e-9


@figure("o1-03-data-lab-halogens", size=(FULL, H), kind="graph",
        alt="A graph of the pKa against the count of halogen atoms from 0 to 3. Four lines start at 4.76. Fluorine goes to 2.58, 1.34 and 0.52, chlorine to 2.87, 1.35 "
            "and 0.51, bromine to 2.90, 1.48 and a ring at 0.72, iodine to 3.17 and ends. A dashed line goes on with the first step of chlorine to -0.91.")
def halogens(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 3.0), (-1, 5), box=(1.1, 1.1, 8.6, 7.6))
    f.axes(x="", y="", xticks=[0, 1, 2, 3], yticks=[-1, 0, 1, 2, 3, 4, 5])
    words(c, 0.6, 8.0, r"$\mathrm{p}K_\mathrm{a}$", "ink", "right")
    words(c, 4.85, 0.3, "halogen atoms in the group beside COOH", "mutedtext")
    c.path([f(0, ZERO), f(3, RULER)], color="muted", width=1.1, dash="dashed")
    words(c, 9.0, f(3, RULER)[1], "with a ruler: $-0.91$", "mutedtext", "right")
    for h, v in LINE.items():
        c.polyline([f(k, a) for k, a in enumerate(v)], color=INK[h], width=1.4)
        for k, a in enumerate(v):
            if h == "Br" and k == 3:
                c.circle(f(k, a), 0.17, fill="white", color=INK[h], width=1.6)
            elif k:
                c.circle(f(k, a), 0.095, fill=INK[h], color="white", width=0.5)
    c.circle(f(0, ZERO), 0.12, fill="ink", color="white", width=0.5)
    words(c, f(0, ZERO)[0] + 0.3, f(0, ZERO)[1] + 0.12, "ethanoic acid", "ink", "right")
    words(c, f(1, 3.17)[0] + 0.2, f(1, 3.17)[1] + 0.2, "I", INK["I"], "right")
    words(c, 9.0, f(3, 0.72)[1] + 0.33, "Br, the hidden value: 0.72", INK["Br"], "right")
    words(c, 9.0, f(3, 0.5)[1] - 0.2, "F 0.52", INK["F"], "right")
    words(c, 10.3, f(3, 0.5)[1] - 0.2, "Cl 0.51", INK["Cl"], "right")
    words(c, 9.6, 7.2, "first step", "mutedtext", "right")
    for k, h in enumerate(INK):
        y = 6.6 - 0.55 * k
        c.segment((9.0, y), (9.5, y), color=INK[h], width=1.6)
        words(c, 9.6, y, NAME[h], INK[h], "right")
        words(c, 12.4, y, f"$-{ZERO - LINE[h][1]:.2f}$", "ink", "left")
