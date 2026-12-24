"""O2, Chapter 11, fig:dzn-best-guest. The energy that is set free when a guest takes a proton in the gas."""

from _o2 import page
from _o2_11 import CENTRE, GREY, OUT, group, say, tint

from chb.figlib import FULL, figure

H = 1.95
VALUES = (("N2", 494, "nitrogen"), ("HCl", 557, "hydrogen chloride"), ("H2O", 691, "water"))      # kJ/mol, the NIST Chemistry WebBook


@figure("o2-11-best-guest-to-leave", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three horizontal bars from zero, in kJ/mol: nitrogen 494, hydrogen chloride 557, water 691. The bar of nitrogen is the shortest one and has a darker colour, with the words: leaves best.")
def bars(c):
    page(c, FULL, H)
    x = lambda v: 3.3 + 0.0122 * v
    for v in (0, 200, 400, 600):
        c.segment((x(v), 1.1), (x(v), 1.25 if v == 600 else 4.6), color="light", width=0.7)
        say(c, x(v), 0.8, str(v))
    say(c, x(350), 0.3, "energy set free when it takes a proton, in kJ/mol")
    for n, (letters, v, name) in enumerate(VALUES):
        y = 4.05 - 1.12 * n
        colour = CENTRE if n == 0 else OUT
        say(c, 3.1, y - 0.2, name, GREY, pos="left")
        group(c, (2.95 - {"N2": 0.2, "HCl": 0.45, "H2O": 0.55}[letters], y + 0.22), letters)
        c.polygon([(x(0), y - 0.34), (x(v), y - 0.34), (x(v), y + 0.34), (x(0), y + 0.34)], color=colour, width=0.9, fill=tint(colour, 0.35 if n == 0 else 0.75))
        say(c, x(v) + 0.12, y, str(v), pos="right")
        if n == 0:
            say(c, x(v) + 0.9, y, "leaves best", CENTRE, pos="right")
