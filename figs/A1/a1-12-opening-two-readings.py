"""A1, Chapter 12, fig:elc-opening. One lemonade and one meter, before and after two buffers."""

from _a1_12 import STRUT, S, beaker, bottle, meter, page, probe

from chb.figlib import FULL, figure

LEMON = "#D9B300"
ZERO, TRUE_S, READ = 6.72, 56.14, 242                 # the old stick of the chapter, and its voltage in the lemonade in mV
WITH = ZERO - READ / TRUE_S
WITHOUT = 7.00 - READ / S                             # what a meter says that believes in a perfect stick
assert f"{WITH:.1f} {WITHOUT:.1f}" == "2.4 2.9"


@figure("a1-12-opening-two-readings", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two beakers with the same yellow lemonade and the same meter. The left meter shows pH 2.9. In the right picture two small bottles with 4.01 and 6.86 stand beside the beaker, and the "
            "meter shows pH 2.4.")
def opening(c):
    page(c, FULL, 2.5)
    for x, ph, foot in ((3.0, WITHOUT, "straight out of the drawer"), (9.4, WITH, "after two buffers")):
        beaker(c, x, 0.85, 2.9, 3.1, 0.78, LEMON)
        probe(c, x - 0.6, 4.6, 1.4)
        c.path([(x - 0.6, 4.6), (x - 0.6, 4.95), (x, 4.95), (x, 5.15)], color="ink", width=1.0)
        meter(c, x, 5.6, f"pH {ph:.1f}")
        c.text((x, 0.4), STRUT + foot, color="mutedtext")
    c.path([(6.3, 0.85), (6.3, 5.9)], color="light", width=1.0)
    bottle(c, 11.65, 0.85, "4.01")
    bottle(c, 12.8, 0.85, "6.86")
