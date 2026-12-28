"""Q2, Chapter 10, fig:irn-two-scales. The scale of the shieldings over the scale of the shifts."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, SMALL, arrow, carbon, page, tms, words

from chb.figlib import figure


@figure("q2-10-shielding-to-shift", size=(FULL, 2.3), kind="graph",
        alt="Two scales one above the other. The upper one, the shielding, grows from left to right from minus 20 to 200. The lower one, the shift, grows from "
            "right to left from 0 to 220. Four atoms are marked: C=O of acetone far left, CH2 and CH3 of ethanol and CH3 of acetone right, tetramethylsilane at 0.")
def fig(c):
    page(c, FULL, 2.3)
    ref = tms()

    def x(s):
        return 1.0 + 11.6 * (s + 25) / 225
    for y, ticks_, side in ((4.0, [(s, f"{s}") for s in range(0, 201, 50)], 1), (1.75, [(ref - d, f"{d}") for d in range(0, 201, 50)], -1)):
        c.segment((1.0, y), (12.6, y), width=0.9)
        for s, name in ticks_:
            c.segment((x(s), y), (x(s), y + 0.12 * side), width=0.8)
            words(c, x(s), y + 0.42 * side, name, size=SMALL)
    words(c, 0.6, 5.2, "shielding / ppm", pos="right")
    words(c, 0.6, 0.55, "shift / ppm", pos="right")
    arrow(c, (3.6, 5.2), (5.2, 5.2))
    arrow(c, (4.6, 0.55), (3.0, 0.55))
    e, a = carbon("ethanol-anti"), carbon("acetone")
    for n, (s, name, hue) in enumerate(((a["CO"], "C=O of acetone", EXACT), (e["CH2"], "CH$_2$ of ethanol", HYBRID), (a["CH3"], "CH$_3$ of acetone", EXACT),
                                       (e["CH3"], "CH$_3$ of ethanol", HYBRID), (ref, "reference", GREY))):
        c.segment((x(s), 1.75), (x(s), 4.0), color=hue, width=1.4, dash="dashed" if hue == GREY else "solid")
        if n == 0:
            words(c, x(s) + 0.12, 2.9, name, pos="right", color=hue, size=SMALL)
        elif n < 4:
            y = 4.1 - 0.6 * n
            words(c, x(e["CH2"]) - 0.6, y, name, pos="left", color=hue, size=SMALL)
            arrow(c, (x(e["CH2"]) - 0.5, y), (x(s) - 0.03, y), color=hue, width=0.8)
    words(c, x(ref) + 0.12, 2.9, "(CH$_3$)$_4$Si", pos="right", size=SMALL, color=GREY)
