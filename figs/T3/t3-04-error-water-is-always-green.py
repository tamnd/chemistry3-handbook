"""T3, Chapter 4, fig:svt-wrong-water. Energy for one dry kilogram with water and with ethanol, at three strengths."""

from _t3 import GONE, STRUT, WATER, page, says
from _t3_04 import WARM_WATER, Paper, dot, dry, with_loss

from chb.figlib import figure


@figure("t3-04-error-water-is-always-green", size=(5.3, 3.4), kind="graph", aspect="auto",
     alt="Three lines on a scale that goes up in steps of ten, for solutions of 2, 10 and 20 percent. Water: 127, 23.3 and 10.4 MJ. Ethanol with 99 percent back lies below it: 72.5, 13.3 and 5.9 MJ. Ethanol with 90 percent back lies above it: 293, 53.8 and 23.9 MJ.")
def wrong(c):
    page(c, 5.3, 3.4)
    p = Paper(c, (1.6, 9.3), (1.5, 7.3), (-1.2, 22), (3, 500), ylog=True)
    p.left((10, 100), "energy for 1 kg of dry product, in MJ", grid=True)
    p.bottom((2, 10, 20), "product in the solution, in percent", grid=True)
    for name, heat, ink, mark, dash in (("ethanol, 90\\% comes back", with_loss(0.90), GONE, "square", None), ("water", WARM_WATER, WATER, "dot", None), ("ethanol, 99\\% comes back", with_loss(0.99), GONE, "ring", "dashed")):
        c.path([p.at(w / 10, dry(w / 1000, heat)) for w in range(20, 201, 2)], color=ink, width=1.6, **({"dash": dash} if dash else {}))
        for w in (2, 10, 20):
            v = dry(w / 100, heat)
            q = p.at(w, v)
            dot(c, q, mark, ink, 0.1)
            up = mark != "ring"
            at = (q[0] - 0.18, q[1]) if w == 2 else (q[0] + (0.12 if up else -0.1) * (w == 10), q[1] + (0.28 if up else -0.28))
            c.text(at, STRUT + (f"{v:.0f}" if v > 100 else f"{v:.1f}"), pos="left" if w == 2 or (w == 10 and not up) else "right" if w == 10 else "center", size="small", gap=0)
        c.text((9.6, p.at(20, dry(0.2, heat))[1]), STRUT + name, pos="right", gap=0, color=ink)
    says(c, 13.2, 7.9, "computed with our round 50 MJ for new ethanol")
