"""A1, Chapter 12, fig:elc-look-here. The whole way from one wire to the other, and the one place where the sample counts."""

from _a1_12 import GREY, STRUT, WRONG, beaker, meter, note, page, reference, tint, wire

from chb.figlib import FULL, figure


@figure("a1-12-look-here-first", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A beaker with a sample. A glass stick with a wire, an inner acid and a thin ball stands in it, and beside it a reference electrode with its own wire, potassium chloride and plug. Both "
            "wires lead to a meter. A red ring lies round the outer skin of the ball: here the sample makes a difference.")
def look(c):
    page(c, FULL, 2.75)
    beaker(c, 6.73, 0.35, 4.6, 3.7, 0.72, "#B8C4D0")
    # The stick, with its ball drawn large.
    c.polygon([(5.45, 1.75), (5.95, 1.75), (5.95, 4.1), (5.45, 4.1)], fill=tint("#0F6868", 0.8), color=None)
    c.circle((5.7, 1.5), 0.52, n=40, fill=tint("#0F6868", 0.8), color="ink", width=2.2)
    c.polygon([(5.45, 1.6), (5.95, 1.6), (5.95, 2.2), (5.45, 2.2)], fill=tint("#0F6868", 0.8), color=None)
    c.path([(5.45, 4.8), (5.45, 1.98)], color="ink", width=1.2)
    c.path([(5.95, 4.8), (5.95, 1.98)], color="ink", width=1.2)
    wire(c, 5.7, 4.95, 1.75, 2.6)
    c.circle((5.7, 1.5), 0.68, n=48, color=WRONG, width=2.2)
    reference(c, 7.9, 4.8, 1.2, 0.62)
    c.path([(5.7, 4.95), (5.7, 5.9), (6.05, 5.9)], color="ink", width=1.0)
    c.path([(7.9, 4.92), (7.9, 5.9), (7.55, 5.9)], color="ink", width=1.0)
    meter(c, 6.8, 5.9, "mV", 1.5)
    for y, words, to in ((4.5, "the same wire", (5.66, 4.4)), (3.75, "the same acid inside", (5.52, 3.5))):
        note(c, 4.0, y, words, to, "left", GREY)
    c.text((2.35, 2.05), STRUT + "Here the sample", color=WRONG)
    c.text((2.35, 1.55), STRUT + "makes a difference.", color=WRONG)
    c.arrow((4.0, 1.75), (4.95, 1.58), color=WRONG, width=1.4)
    for y, words, to in ((4.5, "the same wire", (7.95, 4.4)), (3.75, "the same salt inside", (8.12, 3.4)), (1.6, "nearly the same: the plug", (8.02, 1.22))):
        note(c, 9.55, y, words, to, "right", GREY)
