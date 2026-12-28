"""M3, Chapter 14, fig:las-same-job. The energy of a kilogram and that of a pole, on two scales with the same steps (table of ex:las-poles)."""

from math import log10

from _m3_14 import BACK, BILL, FULL, INK, NAME, H, figure, page, says, words

KEYS = ("Ti", "Mg", "Al", "tube", "St", "Pi")


@figure("m3-14-same-job-not-same-mass", size=(FULL, 3.4), kind="graph",
        alt="Lines from a left scale, megajoules for one kilogram, to a right scale, megajoules for one pole. Titanium 703 to 85, magnesium 265 to 20, aluminium 155 to 14.5, aluminium tube 155 to 4.7, steel 20.1 to 3.2, pine 8.5 to 0.37.")
def job(c):
    page(c, FULL, 3.4)
    x0, x1, y0, up = 4.2, 9.2, 1.0, 1.95

    def y(v, low):
        return y0 + up * log10(v / low)

    for x, low, side in ((x0, 1, "left"), (x1, 0.1, "right")):
        c.path([(x, y0), (x, y0 + 3 * up + 0.35)], arrow="->", width=1.0)
        for p in range(4):
            for k in range(1, 10):
                v = low * 10**p * k
                if v <= low * 1000:
                    d = (0.14 if k == 1 else 0.07) * (1 if side == "left" else -1)
                    c.segment((x, y(v, low)), (x + d, y(v, low)), width=0.7)
    for p in range(4):
        c.segment((x0, y0 + up * p), (x1, y0 + up * p), color="light", width=0.7, layer=BACK)
    for k in KEYS:
        h = H["Al" if k == "tube" else k]
        a, b = (x0, y(h, 1)), (x1, y(BILL[k], 0.1))
        c.path([a, b], color=INK[k], width=1.7, dash="dashed" if k == "tube" else "solid")
        for p in (a, b):
            c.circle(p, 0.09, color="white", width=0.4, fill=INK[k])
        if k != "tube":
            words(c, a[0] - 0.2, a[1], f"{NAME[k]}  {h:g}", pos="left", gap=0, colour=INK[k])
        shown = {"Ti": "85", "Mg": "20", "Al": "14.5", "tube": "4.7", "St": "3.2", "Pi": "0.37"}[k]
        words(c, b[0] + 0.2, b[1] + {"Mg": 0.1, "Al": -0.1, "tube": 0.06, "St": -0.06}.get(k, 0), f"{shown}  {NAME[k]}", pos="right", gap=0, colour=INK[k])
    words(c, x0, 7.75, "one kilogram, in MJ")
    words(c, x1, 7.75, "one pole, in MJ")
    says(c, 13.2, 0.35, "computed; both scales in powers of ten")
