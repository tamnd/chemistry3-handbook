"""P7, Chapter 13, fig:pwr-volts-in-a-row-again. Where are the volts? Three rows of 1.18 V."""

from _p7_13 import CEILING, REST, STEP, STRUT, THREE, WALK, WAY, block, curve, losses, page

from chb.figlib import FULL, MARK, figure

LOADS = (0.0334, 0.90, 1.801)
UNIT = 9.6                                             # cm for one volt


@figure("p7-13-volts-in-a-row-again", size=(FULL, 2.5), kind="drawing",
        alt="Three level rows of the same length, 1.18 volts. At 0.03 amperes for each square centimetre: 0.87 volts for you and 0.30 for the step. At 0.90: 0.71 for you, step 0.42, resistance 0.03, way 0.02. At 1.80: 0.62 for you, "
            "step 0.45, resistance 0.06, way 0.05.")
def row(c):
    page(c, FULL, 2.5)
    x0 = 1.9
    for k, j in enumerate(LOADS):
        y = 4.6 - 1.7 * k
        u = curve(j, THREE, CEILING)
        x = x0 + UNIT * u
        block(c, x0, y, x, y + 0.8, "ink", f"{u:.2f} V for you", k=1)
        for n, (v, colour) in enumerate(zip(losses(j), (STEP, WALK, WAY), strict=True)):
            block(c, x, y, x + UNIT * v, y + 0.8, colour, f"step {v:.2f}" if n == 0 else "")
            if n and k:
                m = x + UNIT * v / 2
                at = m + (-0.55 if n == 1 else 0.35) - (0.15 if k == 1 else 0)
                c.segment((m, y + 0.15), (at, y - 0.18), width=0.5, color="muted", layer=MARK)
                c.text((at, y - 0.18), STRUT + f"{v:.2f}", pos="below", gap=0)
            x += UNIT * v
        assert abs(x - x0 - UNIT * REST) < 1e-9
        c.text((x0, y + 0.4), STRUT + f"{j:.2f} A/cm²", pos="left", gap=4)
    y = 5.85
    c.text((x0 + UNIT * 0.2, y), STRUT + "1.18 V in each row", pos="center")
    for x, colour, words in ((6.2, STEP, "step"), (8.0, WALK, "resistance"), (10.8, WAY, "way")):
        block(c, x, y - 0.14, x + 0.4, y + 0.14, colour)
        c.text((x + 0.4, y), STRUT + words, pos="right", gap=3)
