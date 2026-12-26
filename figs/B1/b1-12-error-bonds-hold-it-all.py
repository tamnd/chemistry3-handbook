"""B1, Chapter 12, fig:dna-error. A pair and a step of stacking on one scale, in kJ/mol at 37 °C."""

from _b1 import DNA, page, tint
from _b1_12 import GREY, HOT, arrow, minus, say, steps
from chb.figlib import FULL, figure

H, CAL = 2.15, 4.184


@figure("b1-12-error-bonds-hold-it-all", size=(FULL, H), kind="graph",
        alt="Three bars on one scale from minus 1 to 6 kilojoules per mole. One pair of G with C gives 2.2, one pair of A with T gives minus 0.3 and points to the left, and one step of stacking gives 5.1 in the mean.")
def f(c):
    page(c, FULL, H)
    table = {r["step"]: (float(r["stacking_kcal_mol"]), float(r["melting_kcal_mol"])) for r in steps() if r["stacking_kcal_mol"]}
    every = {k: v for r in steps() if r["stacking_kcal_mol"] for k, v in ((r["step"], table[r["step"]]), (r["other_strand"], table[r["step"]]))}
    assert len(every) == 16
    stack = -CAL * sum(v[0] for v in every.values()) / 16
    pair = {k: CAL * (every[k][0] - every[k][1]) for k in ("GC", "AT")}
    zero, k = 5.6, 1.15
    for t in range(-1, 7):
        c.segment((zero + k * t, 1.15), (zero + k * t, 4.75), color="ink" if t == 0 else "light", width=0.9 if t == 0 else 0.5)
        c.text((zero + k * t, 0.88), minus(t), gap=0)
    say(c, zero + 6 * k, 0.38, "kJ/mol", pos="left")
    for y, v, words, ink in ((4.2, pair["GC"], "one pair, G with C", HOT), (3.1, pair["AT"], "one pair, A with T", HOT), (2.0, stack, "one step of stacking", DNA)):
        x = zero + k * v
        c.polygon([(zero, y - 0.3), (x, y - 0.3), (x, y + 0.3), (zero, y + 0.3)], color=None, fill=tint(ink, 0.3))
        say(c, 0.3, y, words, "ink", "right")
        say(c, max(x, zero) + 0.15, y, minus(round(v, 1)), ink, "right")
    arrow(c, (zero + 0.3, 5.1), (zero + 1.5, 5.1), GREY)
    say(c, zero + 1.65, 5.1, "holds the helix", GREY, "right")
