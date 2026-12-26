"""P5, Chapter 11, fig:pes-wrong-fast-is-deep. The wrong picture of a fast electron, and the right sum."""

from _p5 import JUMP, LOST, SHAKE, STRUT, WRONG, cross, electron, hook, page, tint
from _p5_11 import PHOTON, panel

from chb.figlib import FULL, figure


@figure("p5-11-wrong-fast-is-deep", size=(FULL, 2.9), kind="drawing",
        alt="Left, crossed out: an electron from the deep level gets a long arrow and one from the upper level a short arrow. Right, with a hook: two columns of 21.22 electronvolts. "
            "The upper electron pays 15.58 and keeps 5.64. The deeper one pays 18.75 and keeps 2.47.")
def fast(c):
    page(c, FULL, 2.9)
    panel(c, 0.05, 0.05, 5.6, 6.65, "wrong", WRONG)
    panel(c, 6.0, 0.05, 13.4, 6.65, "right")
    for y, end, words, name in ((3.9, 3.5, "slow", "held weakly"), (1.5, 5.0, "fast", "deep")):
        c.segment((0.5, y), (2.0, y), width=1.8)
        c.text((0.5, y - 0.05), STRUT + name, pos="below right", gap=1)
        electron(c, 1.6, y)
        c.arrow((1.85, y + 0.25), (end, y + 0.65), color=LOST, width=1.6, dash="dash dot")
        c.text((end - 0.2, y + 0.95), STRUT + words, color=LOST)
    cross(c, 4.75, 5.7, 0.4, width=3.0)
    y0, s = 1.15, 0.225
    for x, price, words in ((7.3, 15.58, "held weakly"), (10.55, 18.75, "held more")):
        top, cut = y0 + s * PHOTON, y0 + s * price
        c.arrow((x, y0), (x, top), color=JUMP, width=1.8)
        c.polygon([(x + 0.3, y0), (x + 1.2, y0), (x + 1.2, cut), (x + 0.3, cut)], fill=tint(SHAKE, 0.85), color=SHAKE, width=0.8)
        c.polygon([(x + 0.3, cut), (x + 1.2, cut), (x + 1.2, top), (x + 0.3, top)], fill=tint(LOST, 0.7), color=LOST, width=0.8)
        c.text((x + 0.75, (y0 + cut) / 2), f"{price:.2f}", size="small")
        c.text((x + 0.75, (cut + top) / 2), f"{PHOTON - price:.2f}", size="small")
        c.text((x + 1.3, (cut + top) / 2), STRUT + "keeps", pos="right", color=LOST)
        c.text((x + 1.3, (y0 + cut) / 2), STRUT + "pays", pos="right", color=SHAKE)
        c.text((x + 0.65, 0.6), STRUT + words)
    c.text((9.6, 6.3), STRUT + "photon 21.22 eV", color=JUMP)
    hook(c, 12.95, 6.2, 0.25)
