"""P4, Chapter 12, fig:cro-bars. The factor of the limit for the products of charges from -4 to +4 at 0.75 nm."""

from _p4_12 import FULL, GREY, MINUS, PLUS, bar, factor, frame, page

from chb.figlib import figure

NAMES = ("3.90", "3.03", "2.24", "1.55", "1", "0.60", "0.33", "0.17", "0.086")


@figure("p4-12-charge-factor-bars", size=(FULL, 2.6), kind="graph",
        alt="Nine bars for the products of charges from minus 4 to plus 4. The factors are 3.90, 3.03, 2.24, 1.55, then 1 without charge, then 0.60, 0.33, "
            "0.17 and 0.086.")
def bars(c):
    page(c, FULL, 2.6)
    f = frame(c, (-4.7, 4.7), (0, 4.4), (1.4, 1.35, 12.9, 5.9))
    f.axes(r"z_\mathrm{A}z_\mathrm{B}", "f", "", "", xticks=list(range(-4, 5)), xticklabels=["-4", "-3", "-2", "-1", "0", "+1", "+2", "+3", "+4"],
           yticks=(0, 1, 2, 3, 4), yat=-4.7)
    f.curve(((-4.7, 4.7), (1, 1)), color="muted", width=0.9, dash="dashed")
    for z, name in zip(range(-4, 5), NAMES, strict=True):
        v = factor(z)
        assert abs(v - float(name)) < 0.0051, (z, v)
        bar(c, *f(z - 0.34, 0), *f(z + 0.34, v), MINUS if z < 0 else PLUS if z else GREY)
        c.label(tuple(f(z, max(v, 1.0 if z > 0 else 0))), name, pos="above", gap=3)
    c.text((2.7, 0.3), "opposite signs, pull", color=MINUS)
    c.text((11.4, 0.3), "equal signs, push", color=PLUS)
