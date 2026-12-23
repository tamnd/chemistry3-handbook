"""A2, Chapter 9, fig:exh-lab-pairs. The left parts of six measured sheets: three substances in DMSO and in heavy water."""

from _a2_09 import FULL, GREY, PROTON, STRUT, WRONG, Sheet, figure, page, trace

PAIRS = (("substance 1", 582, 259, 10.61, 0.09), ("substance 2", 597, 343, 10.26, 0.2), ("substance 3", 583, 92, 10.22, 0.1))
RING = {259: 0.03, 343: 0.2, 92: 0.026}


@figure("a2-09-lab-pairs", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="Six pieces of proton spectra from 11.2 to 6.4 ppm, three in DMSO above and three in heavy water below. In each upper piece a signal stands beyond 10 ppm, "
            "marked OH. In each lower piece this place is empty, and the other signals are still there. Substances 1 and 2 keep a signal near 9.6 with the name CHO.")
def pairs(c):
    page(c, FULL, 3.2)
    for k, (head, dmso, water, at, cut) in enumerate(PAIRS):
        x0 = 0.2 + 4.45 * k
        for j, (record, low) in enumerate(((dmso, 4.55), (water, 1.15))):
            s = Sheet(c, (x0, x0 + 4.15, low, low + 2.75), 11.2, 6.4, "proton", (11, 10, 9, 8, 7) if j else (), "shift in ppm" if j else "", mark=False)
            trace(c, s, record, cut=RING[record] if j else cut, top=0.62, width=0.9)
            if j == 0:
                s.name(at, 0.32 if k == 0 else 0.42 if k == 1 else 0.3, "OH", colour=WRONG, dx=-0.05)
            if k < 2:
                s.name((9.79, 9.77)[k] if j == 0 else (9.6, 9.46)[k], 0.66, "CHO", colour=PROTON, dx=0.1)
            c.text((s.x(6.4), low + 2.35), STRUT + ("in heavy water" if j else "in DMSO"), color=GREY, pos="left", gap=0)
        c.text((x0 + 2.07, 7.6), STRUT + head)
