"""P3, Chapter 9, fig:ice-lab. The syringe with its cap before and after the pull, and the safety glasses."""

from _p3_09 import HEAT, STEAM, WATER, WORK, page, syringe, words

from chb.figlib import FULL, figure


@figure("p3-09-lab-syringe", size=(FULL, 3.5), aspect="auto", kind="apparatus",
        alt="Left: a syringe with the tip up and a cap on it, 5 millilitres of warm water and no air. Right: the same syringe with its piston pulled to 10 millilitres, vapour over the water and small bubbles in it. Beside them a pair of safety glasses.")
def lab(c):
    page(c, FULL, 3.5)
    a = syringe(c, 2.2, 7.6, 1.5, 5, 5)
    b = syringe(c, 7.4, 7.6, 1.5, 10, 5, bubbles=((-0.4, 0.2, 0.06), (0.1, 0.42, 0.08), (-0.25, 0.65, 0.07), (0.35, 0.82, 0.08)))
    words(c, 3.1, a["surface"] - 0.8, "5 mL of water,", WATER, pos="right", size="small")
    words(c, 3.1, a["surface"] - 1.25, "45 to 50 °C", HEAT, pos="right", size="small")
    words(c, 2.65, 8.25, "cap", "mutedtext", pos="right", size="small")
    words(c, 8.3, b["surface"] + 0.85, "vapour, no air", STEAM, pos="right", size="small")
    words(c, 8.3, b["surface"] - 0.7, "bubbles", WATER, pos="right", size="small")
    c.arrow((8.5, b["piston"] + 0.2), (8.5, b["piston"] - 1.1), color=WORK, width=2.2)
    words(c, 8.7, b["piston"] - 0.45, "pull slowly", WORK, pos="right", size="small")
    for x in (2.2, 7.4):
        for m in (5, 10, 15, 20):
            words(c, x - 0.9, 7.6 - 0.3 * m, str(m), "mutedtext", pos="left", size="footnotesize")
    # the glasses
    y = 7.2
    for x in (11.35, 12.55):
        c.rounded_rect(x - 0.5, y - 0.34, x + 0.5, y + 0.34, 0.2, color="ink", width=1.6, fill="#DCE8FB")
    c.segment((11.85, y + 0.08), (12.05, y + 0.08), color="ink", width=1.6)
    for x, s in ((10.85, -1), (13.05, 1)):
        c.path([(x, y + 0.12), (x + 0.22 * s, y + 0.2), (x + 0.28 * s, y - 0.25)], color="ink", width=1.4)
    words(c, 11.95, 6.45, "glasses on", size="small")
