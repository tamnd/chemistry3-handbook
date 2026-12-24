"""P6, Chapter 4, fig:mon-wave-size. The wave, the atom and the way to the next atom, in argon at 25 °C and 1 bar."""

from _p6_04 import BAR, FULL, GREY, K_B, MANY, ROOM, SMALL, WAY, page, sinus, tint, wave, words

from chb.figlib import figure


@figure("p6-04-thermal-wavelength", size=(FULL, 2.4), kind="drawing",
        alt="Two atoms as discs with a width of 376 picometres, on one scale with the distance of 3450 picometres between "
            "their centres. In a lens a wave with the length of 16 picometres, drawn 50 times larger than the rest.")
def f(c):
    page(c, FULL, 2.4)
    apart = 1e12 * (K_B * ROOM / BAR) ** (1 / 3)
    assert abs(apart - 3450) < 5 and round(wave("Ar")) == 16
    k = 9.6 / apart
    x0, x1, y, r = 1.6, 11.2, 1.75, 188 * k
    for x in (x0, x1):
        c.circle((x, y), r, color=GREY, width=1.0, fill=tint(GREY, 0.75))
    c.segment((x0, y - r - 0.1), (x0, 0.75), color=GREY, width=0.5)
    c.segment((x1, y - r - 0.1), (x1, 0.75), color=GREY, width=0.5)
    c.arrow((6.4, 0.85), (x0, 0.85), width=0.9)
    c.arrow((6.4, 0.85), (x1, 0.85), width=0.9)
    words(c, 6.4, 0.45, "mean distance 3450 pm")
    words(c, x0 + r + 0.25, y, "atom, 376 pm", pos="right")
    lens = (6.4, 4.1)
    c.circle(lens, 1.75, color=MANY, width=1.1)
    long = 50 * 16.0 * k
    sinus(c, lens[0] - long / 2, lens[0] + long / 2, 4.2, 0.5, 2, color=WAY, width=1.8)
    c.arrow((lens[0], 3.35), (lens[0] - long / 2, 3.35), width=0.8)
    c.arrow((lens[0], 3.35), (lens[0] + long / 2, 3.35), width=0.8)
    words(c, lens[0], 2.95, "16 pm", color=WAY)
    words(c, lens[0], 5.2, r"wave, $\times 50$", color=WAY, size=SMALL)
    c.segment((x0 + 0.1, y + 0.1), (lens[0] - 1.6, lens[1] + 0.7), color=MANY, width=0.5, dash="dashed")
    c.segment((x0 + 0.1, y - 0.02), (lens[0] - 1.35, lens[1] - 1.1), color=MANY, width=0.5, dash="dashed")
