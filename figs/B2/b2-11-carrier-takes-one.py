"""B2, Chapter 11, fig:mtc-carrier. The two carriers that every ATP of the cell needs."""

from _b2_11 import ELECTRON, PHOSPHATE, PROTON, adp, atp, machine, page, phosphate, proton, say, wall
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-carrier-takes-one", size=(FULL, H), kind="drawing",
        alt="A wall with two machines, outside above and inside below. The left one brings ADP with three minus charges in and ATP with four out. "
            "The right one brings a phosphate and a hydrogen ion in together. Under the left one: one charge goes out. Under the right one: one "
            "hydrogen ion comes in. Below both: together as much as one hydrogen ion that comes in.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 3.55, 4.75)
    machine(c, 2.0, 3.2, 4.8, 5.1)
    machine(c, 8.8, 3.2, 11.6, 5.1)
    say(c, 0.3, 7.2, r"\textbf{outside}", "right")
    say(c, 0.3, 1.95, r"\textbf{inside}", "right")
    adp(c, 2.75, 6.15, 0.36, "")
    say(c, 2.75, 6.9, r"$\mathrm{ADP^{3-}}$")
    c.arrow((2.75, 5.7), (2.75, 2.75), color=PHOSPHATE, width=2.0)
    atp(c, 4.05, 2.3, 0.36, "")
    say(c, 4.65, 2.2, r"$\mathrm{ATP^{4-}}$", "right")
    c.arrow((4.05, 2.8), (4.05, 5.75), color=PHOSPHATE, width=2.0)
    phosphate(c, 9.55, 6.1, 0.13, "")
    say(c, 9.4, 6.55, "phosphate", "center")
    c.arrow((9.55, 5.75), (9.55, 2.75), color=PHOSPHATE, width=2.0)
    proton(c, 10.85, 6.1, 0.17)
    say(c, 10.95, 6.55, r"$\mathrm{H^+}$")
    c.arrow((10.85, 5.75), (10.85, 2.75), color=PROTON, width=2.0)
    say(c, 3.4, 1.35, "one minus charge more goes out:", color=ELECTRON)
    say(c, 3.4, 0.9, "it costs voltage, and no crowd", color=ELECTRON)
    say(c, 10.2, 1.35, "one H⁺ comes in, no charge:", color=PROTON)
    say(c, 10.2, 0.9, "it costs crowd, and no voltage", color=PROTON)
    say(c, 6.8, 0.3, "together as much as one H⁺ that comes in by itself")
