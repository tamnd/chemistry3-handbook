"""B2, Chapter 13, carbon dioxide as a handle."""

import math

from _b2_13 import CLOSED, PHOSPHATE, UP, bend, lines, page, words

from chb.figlib import FULL, figure

H = 2.9


@figure("b2-13-carbon-dioxide-as-a-handle", size=(FULL, H), kind="mechanism",
        alt="Three structures in a row. Pyruvate takes a carbon dioxide, marked red, on its end carbon and becomes oxaloacetate. In oxaloacetate one curved arrow goes from the bond to the red carbon into the bond between the two next carbons, and a second one from the C=O bond to the phosphate. Phosphoenolpyruvate has a C=C bond and a phosphate, and the red carbon dioxide leaves.")
def f(c):
    page(c, FULL, H)
    s = 0.95

    def bond(p, q, double=False, ink="ink"):
        d = math.dist(p, q)
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        a, b = (p[0] + 0.27 * u[0], p[1] + 0.27 * u[1]), (q[0] - 0.27 * u[0], q[1] - 0.27 * u[1])
        for o in ((-0.06, 0.06) if double else (0,)):
            c.segment((a[0] - o * u[1], a[1] + o * u[0]), (b[0] - o * u[1], b[1] + o * u[0]), color=ink, width=1.4)

    def core(x, y, left, enol=False):
        """The three carbons of pyruvate with the middle one at (x, y)."""
        m, o, r = (x, y), (x, y + s), (x + 0.87 * s, y - 0.5 * s)
        q = (x - 0.87 * s, y - 0.5 * s)
        words(c, *m, "C")
        words(c, *o, "O")
        words(c, *q, left, pos="center")
        words(c, r[0] - 0.13, r[1], r"$\mathrm{COO^-}$", pos="right")
        bond(m, o, not enol)
        bond(m, q, enol)
        bond(m, r)
        return m, o, q

    y = 3.3
    core(1.75, y, r"$\mathrm{CH_3}$")
    words(c, 1.75, 0.6, "pyruvate")
    m, o, q = core(6.6, y, r"$\mathrm{CH_2}$")
    h = (q[0], q[1] - s)
    bond(q, h, ink=CLOSED)
    words(c, h[0] + 0.12, h[1], r"$\mathrm{{}^-OOC}$", CLOSED, pos="left")
    words(c, 6.6, 0.6, "oxaloacetate")
    core(11.6, y, r"$\mathrm{CH_2}$", enol=True)
    bond((11.6, y + s), (11.6, y + 2 * s), ink=PHOSPHATE)
    words(c, 11.6 - 0.2, y + 2 * s + 0.02, r"$\mathrm{PO_3^{2-}}$", PHOSPHATE, pos="right")
    words(c, 11.35, 0.6, "phosphoenolpyruvate")
    bend(c, [(q[0] + 0.12, q[1] - 0.52 * s), (q[0] + 0.85, q[1] - 0.6 * s), (0.5 * (m[0] + q[0]) + 0.35, 0.5 * (m[1] + q[1]) - 0.75), (0.5 * (m[0] + q[0]) + 0.05, 0.5 * (m[1] + q[1]) - 0.16)], UP, 1.3)
    p = (o[0] + 1.55, o[1] + 0.75)
    c.circle(p, 0.17, fill=PHOSPHATE, color=PHOSPHATE, width=1.0)
    words(c, p[0] + 0.25, p[1], "of GTP", PHOSPHATE, pos="right")
    bend(c, [(m[0] + 0.14, m[1] + 0.55 * s), (m[0] + 0.9, m[1] + 0.6 * s), (p[0] - 0.35, p[1] - 0.95), (p[0] - 0.05, p[1] - 0.24)], UP, 1.3)
    c.arrow((3.45, y), (4.55, y), width=1.6)
    lines(c, 4.0, y + 1.55, [r"$+\ \mathrm{CO_2}$"], CLOSED)
    lines(c, 4.0, y + 0.62, ["ATP"], PHOSPHATE)
    c.arrow((8.55, y), (9.65, y), width=1.6)
    words(c, 9.1, y - 0.55, r"$-\ \mathrm{CO_2}$", CLOSED)
