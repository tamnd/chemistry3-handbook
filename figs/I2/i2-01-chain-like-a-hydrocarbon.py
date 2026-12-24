"""I2, Chapter 1, fig:wer-hydrocarbon. A chain of CH2 and, below it, the same idea with NH3."""

from _i2_01 import AMMONIA, ball, bond, metal, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-chain-like-a-hydrocarbon", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="Two chains of the same form. Above, four groups CH2 in a row with a CH3 at each end. Below, four groups NH3 in a row between a "
            "cobalt at the left and a chlorine at the right. Each group in the row has one line to the left and one to the right.")
def chain_like_a_hydrocarbon(c):
    page(c, FULL, 1.6)
    r, step, x0 = 0.42, 1.35, 5.2
    for y, words, ends, group, hue in ((3.0, "a chain of carbon", ("CH3", "CH3"), "CH2", "#334155"),
                                       (1.1, "a chain of ammonia", ("Co", "Cl"), "NH3", AMMONIA)):
        c.text((0.3, y), words, pos="right", gap=0)
        at = [(x0 + step * k, y) for k in range(6)]
        for p, q in zip(at, at[1:], strict=False):
            bond(c, p, q, r, r)
        for p in at[1:5]:
            ball(c, p, group, hue, r)
        if group == "CH2":
            ball(c, at[0], ends[0], hue, r)
            ball(c, at[5], ends[1], hue, r)
        else:
            metal(c, at[0], "Co", r)
            ball(c, at[5], "Cl", "#15803D", r)
    c.text((x0 + 2.5 * step, 2.05), "one hand to the left, one to the right", color="muted", gap=0)
