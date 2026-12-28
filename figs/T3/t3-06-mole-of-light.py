"""T3, Chapter 6, fig:nrj-mole-of-light. The energy of a mole of photons over the colours."""

from _t3 import BACK, MARK, page, words
from _t3_06 import HC, colour_of, graph, rect
from chb.figlib import FULL, figure


@figure("t3-06-mole-of-light", size=(FULL, 2.8), kind="spectrum",
        alt="A falling line from 299 kilojoules at 400 nanometres to 171 at 700. Under it a band with the colours from violet to "
            "red. A point at 450 nanometres stands at 266 kilojoules.")
def views(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.5, 1.35, 13.0, 5.9), (400, 700), (0, 350), range(400, 701, 50), range(0, 351, 50), "wavelength, nm", "kJ for one mole of photons")
    for i in range(100):
        lam = 400 + 3 * i
        p, q = f(lam, 0), f(lam + 3, HC / (lam + 1.5))
        rect(c, p[0], p[1], q[0] + 0.01, q[1], None, colour_of(lam + 1.5), 0.45, 0, layer=BACK)
    xs = [400 + 3 * i for i in range(101)]
    f.curve((xs, [HC / x for x in xs]), color="ink", width=1.9)
    for lam, t, dx in ((400, "299", 0.1), (450, "266: the blue lamp", 0.12), (700, "171", -0.75)):
        x, y = f(lam, HC / lam)
        c.circle((x, y), 0.09, fill="ink", color="ink", layer=MARK)
        words(c, x + dx, y + 0.33, t, pos="right")
