"""F3, Chapter 11, fig:man-chain-to-the-kilogram. From a kitchen scale back to the kilogram, for 100 g."""

from _f3_11 import IN, KNOWN, tint

from chb.figlib import FULL, figure

# OIML R 111-1:2004, Table 1, the row of 100 g: how far a weight may be off, in milligrams.
STEPS = (("Planck constant", "no uncertainty"), ("standards of a country", ""), ("class E1", "0.05 mg"), ("class E2", "0.16 mg"), ("class F1", "0.5 mg"),
         ("class F2", "1.6 mg"), ("class M1", "5 mg"), ("kitchen scale", "shows steps of 1 g"))


@figure("f3-11-chain-to-the-kilogram", size=(FULL, 2.6), kind="drawing",
        alt="Eight steps of a stair that goes down from left to right: the Planck constant, the standards of a country, weights of the classes E1, "
            "E2, F1, F2 and M1, and a kitchen scale. Beside the weights stand 0.05, 0.16, 0.5, 1.6 and 5 milligrams.")
def chain(c):
    n = len(STEPS)
    for k, (name, off) in enumerate(STEPS):
        x, y = 0.42 * k, 0.31 * (n - 1 - k)
        color = KNOWN if k == 0 else IN
        c.polygon([(x, y), (x + 1.75, y), (x + 1.75, y + 0.25), (x, y + 0.25)], fill=tint(color, 0.78), color=color, width=0.8)
        c.text((x + 0.875, y + 0.125), name, pos="center", size="footnotesize")
        if off:
            c.text((x + 1.75, y + 0.125), off, pos="right", gap=6, size="footnotesize", color="ink" if k < n - 1 else "muted")
    c.arrow((6.1, 0.42), (4.1, 2.35), color="muted", width=0.9)
    c.text((5.3, 1.25), "tested with the one above", pos="right", gap=4, size="footnotesize", color="muted")
