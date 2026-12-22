"""F3, Chapter 5, fig:bud-shares. The uncertainties laid end to end, and their squares."""

from _f3_05 import BUDGET, LATER, MEAN, READ, SHARE

from chb.figlib import FULL, figure, tint

COLOUR = {"marks": MEAN, "scale": READ, "hand": LATER, "steps": "ink", "temperature": "ink"}


@figure("f3-05-shares", size=(FULL * 0.95, 1.9), kind="graph",
        alt="Two bars of equal length, each divided into the lines of the budget. The upper bar has the uncertainties: marks 58 percent of the "
            "length, scale 29, hand 11, steps and temperature 3 together. The lower bar has the squares: marks 78 percent, scale 19, hand 3, "
            "and the last two cannot be seen.")
def shares(c):
    long, whole = 18.0, sum(BUDGET.values())
    part = {k: 100 * u / whole for k, u in BUDGET.items()}
    assert [f"{p:.0f}" for p in part.values()] == ["58", "29", "11", "2", "1"], part
    ends = []
    for y, sizes, name in ((2.6, part, "uncertainties"), (0, SHARE, "squares")):
        x, cuts = 0.0, []
        for k, p in sizes.items():
            w = long * p / 100
            c.polygon([(x, y), (x + w, y), (x + w, y + 1.2), (x, y + 1.2)], color=COLOUR[k], width=0.6, fill=tint(COLOUR[k], 0.65))
            words = f"{k} {p:.0f}" + r"\%"
            if w > 3:
                c.text((x + w / 2, y + 0.6), words, color=COLOUR[k])
            elif k == "hand":
                c.text((x + w / 2, y + 1.7 if y else -0.55), words, color=COLOUR[k])
            x += w
            cuts.append(x)
        ends.append(cuts)
        c.text((-0.3, y + 0.6), name, pos="left", gap=0)
    for a, b in list(zip(*ends, strict=True))[:3]:
        c.segment((a, 2.6), (b, 1.2), color="muted", width=0.6, dash="dashed")
    c.text((long + 0.3, 3.2), "steps, temperature", pos="right", gap=0)
