"""P2, Chapter 6, fig:fas-shrinking-boxes. The gas of run 26 at three times: each 7.75 minutes take one half of the N2O5."""

import math

from _p2_06 import N2O5, PI_26, time26

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import chem as ch

START = 16
EACH = PI_26 / START                                   # mmHg, the pressure that one drawn molecule stands for


def pentoxide():
    """N2O5 as balls: an O atom between two N atoms, and two more O atoms on each N atom."""
    d, out = 0.78, [("O", 0.0, 0.0)]
    for bridge in (213, -33):
        n = (d * math.cos(math.radians(bridge)), d * math.sin(math.radians(bridge)))
        out.append(("N", *n))
        for turn in (120, -120):
            a = math.radians(bridge + 180 + turn)
            out.append(("O", n[0] + d * math.cos(a), n[1] + d * math.sin(a)))
    return out


@figure("p2-06-shrinking-boxes", size=(FULL, 2.35), panels=3, kind="particles",
        alt="Three boxes of the same size. At the start: sixteen N2O5 molecules. After 7.8 minutes: eight N2O5, "
            "sixteen NO2 and four O2. After 15.5 minutes: four N2O5, twenty-four NO2 and six O2.")
def shrinking_boxes(*panels):
    shapes = {"N2O5": pentoxide()}
    r = 0.29
    for c, times, seed in zip(panels, (0, 4, 6), (5, 11, 7), strict=True):
        now = ch.react({"N2O5": START}, {"N2O5": 2}, {"NO2": 4, "O2": 1}, times=times) if times else {"N2O5": START}
        ch.conserved({"N2O5": START}, now)
        t = time26(now["N2O5"] * EACH) if times else 0
        v = ch.fill(c, ch.box(c, 0, 0, 12, 10), now, r=r, seed=seed, shapes=shapes)
        for s, x, y in v.places:
            if s == "N2O5":
                c.circle((x, y), 1.72 * r / 0.5, color=None, fill=tint(N2O5, 0.62), layer=FILL)
        c.text((6, 10.9), f"{t:.1f} min" if times else "start")
        c.label((6, -0.9), rf"{now['N2O5']}\;" + ch.tex("N2O5"),
                pos="center", color=N2O5)
        if times:
            rest = r",\;".join(rf"{now[s]}\;{ch.tex(s)}" for s in ("NO2", "O2"))
            c.label((6, -2.3), rest, pos="center")
        c.view(0, 12, -2.8, 11.4)
    ch.not_to_scale(panels[0], (6, -2.3))
