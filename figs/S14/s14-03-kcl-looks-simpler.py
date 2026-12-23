"""S14, Chapter 3, fig:brg-kcl-looks-simpler. The peaks of the layers below a cut corner, for NaCl and for KCl.

The layers of chloride are a/sqrt(3) apart, and a metal layer stands half way. When the number n is even, both kinds are in
step and their electrons add up; when it is odd, they work against each other. The height is the square of this sum, and it
gets smaller with the angle by a drawn rule.
"""

import math

from _s14_03 import MARK, MINUS, PLUS, SALT, STRUT, SYLVITE, bragg, curve, page, ph

from chb.figlib import FULL, figure


def peaks(edge, metal):
    out = []
    for n in (1, 2, 3, 4):
        a = bragg(edge / math.sqrt(3), n)
        if a < 44:
            total = 18 + metal if n % 2 == 0 else 18 - metal
            out.append((a, total, 300 * (total / 36) ** 2 / n ** 1.2))
    return out


@figure("s14-03-kcl-looks-simpler", size=(FULL, 3.4), kind="graph",
        alt="Two curves over the angle. For sodium chloride there are four peaks: a weak one at 9.7 degrees, a high one at 19.8, a tiny one at 30.5 and a middle one at 42.5. For potassium chloride there are two peaks, at 17.6 and 37.3 degrees. At 8.7 and at 27.0 degrees dashed lines mark places where nothing stands.")
def kcl_simpler(c):
    page(c, FULL, 3.4)
    for y, name, edge, metal, sign in ((4.75, "NaCl", SALT, 10, "Na"), (1.25, "KCl", SYLVITE, 18, "K")):
        f = ph.Frame(c, (0, 45), (0, 150), box=(3.6, y, 12.8, y + 2.7))
        f.axes("", "", xticks=range(0, 46, 5), xticklabels=[f"{t}°" for t in range(0, 46, 5)], yticks=(), over=(0.25, 0.2), grid=False)
        found = peaks(edge, metal)
        curve(c, f, [(a, h) for a, _, h in found if h], wide=0.25)
        for a, total, h in found:
            if total:
                c.label(f(a, h + 6), rf"{a:.1f}°", pos="above", gap=1)
            else:
                c.path([f(a, 0), f(a, 62)], color=MARK, width=1.1, dash="dashed")
                c.text(f(a, 66), STRUT + "nothing", pos="above", color=MARK, gap=0)
        c.label((1.45, y + 3.0), rf"\mathrm{{{name}}}", pos="center", size="large")
        # the layers below the cut corner, chloride and metal in turn
        for k in range(5):
            v = y + 2.35 - 0.5 * k
            plus = k % 2 == 1
            for i in range(5):
                r = (0.13 if metal == 10 else 0.18) if plus else 0.19
                c.circle((0.5 + 0.42 * i + (0.21 if plus else 0), v), r, color="white", width=0.4, fill=PLUS if plus else MINUS)
            if k < 2:
                c.label((2.95, v), rf"\mathrm{{{sign}^{{+}}}}" if plus else r"\mathrm{Cl^{-}}", pos="center", color=PLUS if plus else MINUS, size="small")
    c.text((8.2, 0.3), STRUT + "angle between the beam and the layers")
