"""S13, Chapter 6, fig:tea-full-shell-is-a-count. Na+ and Ne have the same shells and different prices."""

from _s13 import page, shells
from _s13_06 import PRICES, core, eV

from chb.figlib import FULL, figure

NEXT = {"Ne": PRICES["Ne"][0], "Na": PRICES["Na"][1]}
assert [eV(v) for v in NEXT.values()] == ["21.6", "47.3"] and eV(PRICES["Na"][0]) == "5.14"


@figure("s13-06-full-shell-is-a-count", size=(FULL, 2.7), kind="drawing",
        alt="Left, a neon atom, right, a sodium ion with the charge plus 1. Both have a ring with 2 and a ring with 8 electrons. The "
            "nucleus of neon has 10 plus and that of sodium 11 plus. The next electron costs 21.6 electronvolts from neon and 47.3 from "
            "the sodium ion. Under the ion stands a bill: 5.14 electronvolts were paid from outside to make it.")
def full(c):
    page(c, FULL, 2.7)
    for x, s, z, name in ((3.2, "Ne", 10, r"\mathrm{Ne}"), (10.0, "Na", 11, r"\mathrm{Na^+}")):
        shells(c, x, 4.65, (2, 8), first=0.75, step=0.75, r=0.14)
        core(c, x, 4.65, z, r=0.38)
        c.label((x, 2.55), rf"{name}:\ \text{{2, 8}}", pos="center")
        c.text((x, 1.95), f"next electron: {eV(NEXT[s])} eV")
    c.rounded_rect(7.9, 0.45, 12.1, 1.35, 0.1, color="ink", width=0.8, fill="white")
    c.text((10.0, 0.9), "paid to make it: 5.14 eV")
    c.text((3.2, 0.9), "same count, other nucleus")
