"""A1, Chapter 12, fig:elc-check-moves. Two cells for the check."""

from _a1_12 import STRUT, beaker, meter, page, probe, reference, wire

from chb.figlib import FULL, figure


@figure("a1-12-check-who-moves", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Cell A: a bare silver wire and a reference electrode in silver nitrate of 0.001 mol/L; the meter has its plus at the silver wire. Cell B: a glass stick and a reference electrode in a "
            "buffer; the meter shows no sign.")
def cells(c):
    page(c, FULL, 2.6)
    for x, name, foot in ((3.4, "A", "silver nitrate, 0.001 mol/L"), (10.05, "B", "a buffer")):
        beaker(c, x, 0.8, 3.3, 3.0, 0.74, "#B8C4D0")
        c.text((x, 0.35), STRUT + foot, color="mutedtext")
        c.text((x - 2.75, 5.9), rf"\textbf{{{name}}}")
        reference(c, x + 0.85, 4.35, 1.35, 0.55)
        c.path([(x - 0.85, 4.45), (x - 0.85, 5.6), (x - 0.7, 5.6)], color="ink", width=1.0)
        c.path([(x + 0.85, 4.45), (x + 0.85, 5.6), (x + 0.7, 5.6)], color="ink", width=1.0)
        meter(c, x, 5.6, "mV", 1.4)
        c.text((x + 1.25, 4.45), STRUT + "Ref", pos="right", gap=0)
    wire(c, 2.55, 4.5, 1.35, w=0.13)
    c.text((2.05, 4.1), STRUT + "silver", pos="left", gap=0)
    c.text((2.3, 5.3), "$+$")
    c.text((4.5, 5.3), "$-$")
    probe(c, 9.2, 4.5, 1.3, 0.2)
    c.text((8.75, 4.1), STRUT + "glass", pos="left", gap=0)
