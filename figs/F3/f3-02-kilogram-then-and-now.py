"""F3, Chapter 2, fig:usi-kilogram-then-and-now. The metal cylinder and the Planck constant change places in 2019."""

from _f3_02 import GOOD, POINT, lock, oval, tint

from chb.figlib import FULL, figure

# (caption, mass of the cylinder, is it exact, Planck constant, is it exact). CODATA 2014 and the SI Brochure, Section 2.3.1.
CASES = (("until 2019", "1 kg", True, "6.626 070 040(81)", False), ("now", "1.000 000 00(1) kg", False, "6.626 070 15", True))


@figure("f3-02-kilogram-then-and-now", size=(FULL, 1.75), panels=2, cols=2, kind="drawing",
        alt="Two pictures, each with a metal cylinder and a box for the Planck constant. Until 2019 the cylinder has a lock and says 1 "
            "kilogram, and the constant is 6.626 070 040 with an uncertainty of 81 in the last digits. Now the constant has the lock and "
            "says 6.626 070 15, and the cylinder says 1.000 000 00 with an uncertainty of 1 in the last digit.")
def kilogram_then_and_now(cs):
    for c, (words, mass, exact, number, fixed) in zip(cs, CASES, strict=True):
        c.polygon(oval(0.75, 0.35, 0.55, 0.16, 20, 40) + oval(0.75, 1.75, 0.55, 0.16, 0, 20), color=GOOD, width=0.9, fill=tint(GOOD, 0.6))
        c.polygon(oval(0.75, 1.75, 0.55, 0.16), color=GOOD, width=0.9, fill=tint(GOOD, 0.85))
        for x, y, name, value, ok in ((1.75, 1.25, "mass of the metal", mass, exact), (1.75, -1.15, r"$h$, in $10^{-34}$ J s", number, fixed)):
            colour = GOOD if ok else POINT
            c.text((x, y + 0.42), name, pos="right", gap=0)
            c.text((x, y - 0.12), value, pos="right", gap=0, color=colour)
            if ok:
                lock(c, x + 0.25, y - 0.8, colour, 0.85)
            c.text((x + (0.7 if ok else 0), y - 0.72), "exact" if ok else "measured", pos="right", gap=0, color=colour)
        c.polygon([(0.2, -1.9), (1.3, -1.9), (1.3, -0.65), (0.2, -0.65)], color=GOOD, width=0.9, fill=tint(GOOD, 0.85))
        c.label((0.75, -1.27), "h", pos="center", size="large")
        c.text((7.2, 0), " ", pos="center")
        c.caption = words
