"""I2, Chapter 1, fig:wer-answer-valley. The four salts with their brackets, and the two that are only foretold."""

from _i2_01 import bracket_ions, f, page, readings, value

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
HUE, OPEN = "#1D4ED8", "#475569"


@figure("i2-01-answer-valley", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the molar conductivity against the number of ammonia on platinum with four hands. Full points: Y with six, 522.9; Z with "
            "four, 228.9; X with two, 3.52; W with none, 256.8. Open rings, a forecast: about 400 for five and about 100 for three. Beside each "
            "stands the bracket.")
def answer_valley(c):
    page(c, FULL, 3.0)
    full = ((6, "Y", value("Chlorid der Base von Drechsel"), "[Pt(NH3)6]Cl4"), (4, "Z", value("Platinidiamminchlorid"), "[PtCl2(NH3)4]Cl2"),
            (2, "X", readings()[1]["Platiniamminchlorid"][0][1], "[PtCl4(NH3)2]"), (0, "W", 256.8, "K2[PtCl6]"))
    rings = ((5, 400, "[PtCl(NH3)5]Cl3"), (3, 100, "[PtCl3(NH3)3]Cl"))
    assert [bracket_ions(4, 4, n) for n in (6, 5, 4, 3, 2)] + [bracket_ions(4, 6, 0)] == [5, 4, 3, 2, 0, 3]
    g = ph.Frame(c, (0, 6), (0, 600), box=(1.3, 1.15, 11.4, 7.2))
    g.axes("", "", "", "", xticks=range(7), xticklabels=[str(6 - k) for k in range(7)], yticks=range(0, 601, 100), over=0.12)
    line = {n: v for n, _, v, _ in full} | {n: v for n, v, _ in rings}
    c.path([g(6 - n, line[n]) for n in sorted(line, reverse=True) if n in (6, 5, 4, 3, 2, 0)], color=HUE, width=1.0, dash="dashed")
    where = {6: (0.25, 0.1, "right"), 4: (0.3, 0.15, "right"), 2: (-1.35, 0.32, "left"), 0: (-0.1, 0.5, "center")}
    for n, letter, v, formula in full:
        p = g(6 - n, v)
        c.circle(p, 0.11, fill=HUE, color=HUE, width=0.5)
        dx, dy, side = where[n]
        if n == 2:
            c.segment((p[0] - 1.25, p[1] + 0.28), (p[0] - 0.18, p[1] + 0.05), color="muted", width=0.8)
        c.text((p[0] + dx, p[1] + dy), rf"\textbf{{{letter}}} {v:g} \enspace {f(formula)}", pos=side, gap=0, color=HUE)
    for n, v, formula in rings:
        p = g(6 - n, v)
        c.circle(p, 0.13, fill="white", color=OPEN, width=1.3)
        right = n == 5
        c.text((p[0] + (0.28 if right else -0.28), p[1] + (0.2 if right else -0.12)), rf"about {v} \enspace {f(formula)}", pos="right" if right else "left", gap=0, color=OPEN)
    c.text((6.35, 0.3), "number of ammonia", gap=0)
    c.text((0.15, 7.2), r"$\mu$", pos="right", gap=0)
