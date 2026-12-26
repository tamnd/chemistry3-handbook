"""O1, Chapter 8, fig:sub-leavers. Leaving groups on the scale of the acids that they make with a proton."""

from _o1_08 import OUT, page, tint, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

# iodide: the table of LibreTexts, Morsch 11.3; hydrogen fluoride: Chapter 8 of P2; the others Table A of the volume
LEAVE = (("I^-", -9.0, "-9"), ("Cl^-", PKA["hydrogen chloride"][0], "-7"), ("H_2O", PKA["oxonium"][0], "0"), ("F^-", 3.16, "3.16"), ("HO^-", PKA["water"][0], "14.00"),
         ("H_2N^-", PKA["ammonia"][0], "35"), ("H_3C^-", PKA["methane"][0], "56"))
assert all(abs(float(t) - v) < 1e-9 for _, v, t in LEAVE)


@figure("o1-08-ladder-of-leavers", size=(FULL, 1.75), kind="graph",
        alt="A scale of the pKa of the acid from minus 10 to 60. Iodide at minus 9, chloride at minus 7 and water at 0 stand in a dark zone: they leave in many reactions. "
            "Fluoride at 3.16 stands in a pale zone: seldom. Hydroxide at 14, amide at 35 and methanide at 56 have an empty zone: not by themselves.")
def leavers(c):
    page(c, FULL, 1.75)
    X = lambda v: 1.35 + 11.1 * (v + 10) / 70
    y = 1.85
    for a, b, k, text, at, side in ((-11, 1.6, 0.35, "leave in many reactions", -11, "right"), (1.6, 6.5, 0.7, "seldom", 4.0, "center"),
                              (6.5, 63, 0.92, "not by themselves", 36, "center")):
        c.polygon([(X(a), y - 0.32), (X(b), y - 0.32), (X(b), y + 0.32), (X(a), y + 0.32)], fill=tint(OUT, k), color=None)
        words(c, X(at), 3.95 if text != "seldom" else 3.4, text, "ink", side)
    for v in range(-10, 61, 10):
        c.segment((X(v), y - 0.32), (X(v), y - 0.45), color="ink", width=0.7)
        c.text((X(v), y - 0.72), "$%d$" % v)
    for name, v, _ in LEAVE:
        up = 0.95 if name != "Cl^-" else 0.95
        c.circle((X(v), y), 0.11, fill="ink", color=None)
        c.segment((X(v), y), (X(v), y + up - 0.28), color="ink", width=0.7)
        x = X(v) + {"I^-": -0.12, "Cl^-": 0.12, "H_2O": 0, "F^-": 0.1}.get(name, 0)
        c.label((x, y + up), r"\mathrm{%s}" % name, pos="center", color=OUT)
    words(c, X(25), 0.4, r"$\mathrm{p}K_\mathrm{a}$ of the acid that the group makes with a proton", "mutedtext")
