"""P4, Chapter 8, fig:pas-narrow-the-pass. The still picture of interactive/narrow-the-pass."""

from _p4_08 import FULL, INK, PASS, SMALL, R, boxed, land, math, page, text, walker

from chb.figlib import figure

H = 2.45
WIDTH = 20                                # metres; the comparison has 10 metres and 60 walkers per hour
HOUR, DS = 6 * WIDTH, R * math.log(WIDTH / 10)
assert (HOUR, round(DS, 1)) == (120, 5.8)


@figure("p4-08-narrow-the-pass", size=(FULL, H), kind="drawing",
        alt="A ridge with a flat pass, 20 metres wide, at a fixed height. A row of walkers goes through it. A card says 120 walkers per hour, twice as many as at 10 metres, and an entropy that is 5.8 "
            "joules per kelvin and mole higher.")
def narrow(c):
    page(c, FULL, H)
    m, g, top = 4.6, WIDTH * 0.075, 2.7
    land(c, [(0.1, 4.6), (0.8, 5.4), (1.5, 4.8), (m - g - 0.5, 4.2), (m - g, top), (m + g, top), (m + g + 0.5, 4.2), (7.8, 5.0), (8.5, 5.6), (9.1, 4.8)], 0.7)
    for i in range(4):
        walker(c, m + (i - 1.5) * 0.68, top, 0.75, PASS)
    c.arrow((m - g, 2.35), (m + g, 2.35), color=PASS, width=1.2, both=True)
    text(c, m, 1.95, f"{WIDTH} m", PASS)
    c.arrow((0.9, 0.7), (0.9, top), color=INK, width=1.0, both=True)
    c.segment((0.75, top), (m - g, top), color=INK, width=0.6, dash="dashed")
    c.text((0.9, 1.6), "height: fixed", pos="right", gap=5, size=SMALL, color=INK)
    boxed(c, 9.6, 1.5, 13.2, 5.0, f"{HOUR} per hour", "2 times as many", "as with 10 m", "", r"$\Delta S^\ddagger$ is higher by", rf"$R\ln 2 = {DS:.1f}$ J/(K mol)", color=PASS, step=0.5)
