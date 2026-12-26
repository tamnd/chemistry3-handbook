"""B1, Chapter 12, fig:dna-stack. What stacking and pairing give for the ten kinds of steps, in kJ/mol."""

from _b1 import DNA, page, tint
from _b1_12 import GREY, HOT, arrow, minus, say, steps
from chb.figlib import FULL, figure

H, CAL = 3.5, 4.184


@figure("b1-12-stack-does-most", size=(FULL, H), kind="graph",
        alt="Ten rows, one for each kind of step, with a dark bar for stacking and a light orange one for pairing, in kilojoules per mole. All bars of stacking go to the left, from minus 0.8 for T A to minus 9.1 for G C. The bars of pairing are short: 0.3 to the right for the steps with only A and T, 1.0 to the left for the mixed ones, and 2.2 to the left for the steps with only G and C.")
def f(c):
    page(c, FULL, H)
    rows = sorted(((float(r["stacking_kcal_mol"]) * CAL, (float(r["melting_kcal_mol"]) - float(r["stacking_kcal_mol"])) * CAL, r["step"], r["other_strand"])
                   for r in steps() if r["stacking_kcal_mol"]), key=lambda r: r[0])
    assert len(rows) == 10
    zero, k, top = 11.2, 0.92, 7.75
    for t in (-10, -8, -6, -4, -2, 0, 1):
        c.segment((zero + k * t, 1.25), (zero + k * t, 8.05), color="ink" if t == 0 else "light", width=0.9 if t == 0 else 0.5)
        c.text((zero + k * t, 0.98), minus(t), gap=0)
    say(c, zero + k, 0.42, "kJ/mol", pos="left")
    for i, (stack, pair, a, _) in enumerate(rows):
        y = top - 0.67 * i
        say(c, 0.35, y, f"{a[0]}::{a[1]}", DNA, "right")
        for v, d, ink in ((stack, 0.13, tint(DNA, 0.15)), (pair, -0.13, tint(HOT, 0.35))):
            x = zero + k * v
            c.polygon([(zero, y + d - 0.11), (x, y + d - 0.11), (x, y + d + 0.11), (zero, y + d + 0.11)], color=None, fill=ink)
    arrow(c, (3.2, 8.45), (1.95, 8.45), GREY)
    say(c, 3.3, 8.45, "holds the helix", GREY, "right")
    arrow(c, (12.3, 8.45), (12.95, 8.45), GREY)
    say(c, 12.2, 8.45, "pulls it apart", GREY, "left")
    for y, ink, words in ((3.0, tint(DNA, 0.15), "stacking"), (2.45, tint(HOT, 0.35), "pairing")):
        c.polygon([(3.4, y - 0.11), (3.95, y - 0.11), (3.95, y + 0.11), (3.4, y + 0.11)], color=None, fill=ink)
        say(c, 4.1, y, words, "ink", "right")
