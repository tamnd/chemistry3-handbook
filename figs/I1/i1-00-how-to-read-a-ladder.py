"""I1, How to use this book, fig:i1-how-to-read-a-ladder. The ladder of table salt to scale, with the five things to read."""

from _i1_00 import DOWN, MARK, STRUT, UP, page
from _i1_02 import HEAT, ION, lattice, say, step
from chb.figlib import FULL, figure

NA, HALF_CL2, SALT = HEAT["Na(g)"], HEAT["Cl(g)"], HEAT["NaCl(cr)"]
E_NA, E_CL = ION["Na+"] - NA, ION["Cl-"] - HALF_CL2
RUNGS = (r"\mathrm{Na(g)}", r"\mathrm{Na(g),\ Cl(g)}", r"\mathrm{Na^+(g),\ Cl(g)}", r"\mathrm{Na^+(g),\ Cl^-(g)}")


def number(c, x, y, n):
    c.circle((x, y), 0.24, fill=MARK, color="white", width=1.0)
    c.text((x, y), rf"\textbf{{{n}}}", color="white", size="small", gap=0)


@figure("i1-00-how-to-read-a-ladder", size=(FULL, 3.1), aspect="auto", kind="energy-profile",
        alt="The ladder of table salt to scale, in kJ for one mole, with five numbers. 1: the line of the elements, height zero. 2: three blue arrows go up and cost 107.3, 121.7 and 502.0; a brown arrow of 354.8 goes down. "
            "3: the last level, the crystal, lies 411.2 below the zero, so the salt can exist. 4: the longest arrow, 787.4 down, is the ions that fall into the crystal. 5: a dashed arrow with a question mark stands for a number that is a guess.")
def read(c):
    page(c, FULL, 3.1)
    k, y0, w = 0.00545, 2.85, 1.6
    at, x = 0.0, 2.75
    c.segment((0.35, y0), (x, y0), width=1.8)
    c.label((0.35, y0), r"\mathrm{Na(s),\ \tfrac12\,Cl_2(g)}", pos="above right", gap=4, size="footnotesize")
    c.text((0.95, y0), STRUT + "the elements: zero", pos="below right", gap=3, size="small")
    c.segment((x, y0), (9.0, y0), color="muted", width=0.7, dash="dashed")
    for (e, p), rung, aside in zip(((NA, 107.32), (HALF_CL2, 121.68), (E_NA, 502.04), (E_CL, 354.81)), RUNGS, (0, -0.2, 0, 0.6), strict=True):
        up = e > 0
        step(c, x, y0 + k * at, y0 + k * (at + e), (r"{+}" if up else r"{-}") + say(e, p, 1), pos="right", width=2.4)
        at += e
        c.segment((x, y0 + k * at), (x + w, y0 + k * at), width=1.5)
        c.label((x + w / 2 + aside, y0 + k * at), rung, pos="above", gap=3, size="footnotesize")
        x += w
    top, low = y0 + k * at, y0 + k * SALT
    assert abs(top + k * -lattice("NaCl") - low) < 1e-6 and low < y0
    c.segment((x, top), (x + 0.5, top), width=1.5)
    step(c, x + 0.25, top, low, r"{-}" + say(lattice("NaCl"), 787.38, 1), pos="right", width=3.2, at=0.62)
    c.segment((x - 1.9, low), (x + 0.9, low), width=2.2)
    c.label((x - 0.1, low), r"\mathrm{NaCl(s)}", pos="above left", gap=4, size="footnotesize")
    assert round(SALT) == -411
    c.text((x - 2.55, low), STRUT + "411.2 below the zero: the salt can exist", pos="left", gap=0, size="small")
    c.text((4.6, 6.0), STRUT + "up costs", pos="left", gap=0, size="small", color=UP)
    c.text((8.0, 7.35), STRUT + "down gives back", pos="right", gap=0, size="small", color=DOWN)
    c.text((x + 0.55, top - 0.75), STRUT + "the longest", pos="right", gap=0, size="small")
    c.text((x + 0.55, top - 1.17), STRUT + "arrow pays", pos="right", gap=0, size="small")
    gx = 12.75                                           # a made-up step: the sign of a number that nobody has measured
    c.arrow((gx, 4.7), (gx, 6.5), color="muted", width=2.0, dash="dashed")
    c.circle((gx, 5.6), 0.26, fill="white", color="ink", width=1.0)
    c.text((gx, 5.6), "?", gap=0, size="small")
    c.text((gx, 4.4), STRUT + "a guess", gap=0, size="small", color="muted")
    for n, (a, b) in {1: (0.6, y0 - 0.32), 2: (4.9, 6.0), 3: (x - 2.25, low), 4: (x + 0.85, top - 0.25), 5: (gx, 6.95)}.items():
        number(c, a, b, n)
