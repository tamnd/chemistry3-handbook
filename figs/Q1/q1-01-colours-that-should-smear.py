"""Q1, Chapter 1, fig:col-colours. The light of the falling electron without a gap, and the four measured lines of hydrogen."""

from _q1 import GREY, page
from _q1_01 import turn

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

NIGHT = "#161A22"
LINES = (656.28, 486.13, 434.05, 410.17)      # nm in air, as in P1, Chapter 5
LO, HI = 380, 710


def rgb(w):
    """An approximate colour of light, as in P1, Chapter 5. No screen and no ink can show the true one."""
    if w < 440:
        c = ((440 - w) / 60, 0.0, 1.0)
    elif w < 490:
        c = (0.0, (w - 440) / 50, 1.0)
    elif w < 510:
        c = (0.0, 1.0, (510 - w) / 20)
    elif w < 580:
        c = ((w - 510) / 70, 1.0, 0.0)
    elif w < 645:
        c = (1.0, (645 - w) / 65, 0.0)
    else:
        c = (1.0, 0.0, 0.0)
    k = 1.0 if 420 <= w <= 680 else (0.35 + 0.65 * (w - 380) / 40 if w < 420 else 0.35 + 0.65 * (750 - w) / 70)
    return "#" + "".join(f"{round(255 * (max(0, k * x)) ** 0.8):02X}" for x in c)


@figure("q1-01-colours-that-should-smear", size=(FULL, 2.3), kind="spectrum", aspect="auto",
        alt="Two strips of a spectrum with the same scale from 380 to 710 nanometres. Above, all colours without a gap, as a falling "
            "electron would send them out, with the distances 225, 250, 275 and 313 picometres written over them. Below, the strip of "
            "a lamp with hydrogen: dark, with four lines at 410, 434, 486 and 656 nanometres.")
def colours(c):
    page(c, FULL, 2.3)
    x0, x1 = 0.4, 12.6

    def x(w):
        return x0 + (x1 - x0) * (w - LO) / (HI - LO)

    n = 110
    for k in range(n):
        a, b = LO + (HI - LO) * k / n, LO + (HI - LO) * (k + 1) / n
        c.polygon([(x(a) - 0.01, 3.5), (x(b) + 0.01, 3.5), (x(b) + 0.01, 4.4), (x(a) - 0.01, 4.4)], fill=rgb((a + b) / 2), color=None)
    c.polygon([(x0, 1.0), (x1, 1.0), (x1, 1.9), (x0, 1.9)], fill=NIGHT, color=None)
    for w in LINES:
        c.segment((x(w), 1.0), (x(w), 1.9), color=rgb(w), width=2.2)
        c.text((x(w), 1.9), f"{w:.0f}", pos="above", gap=2, size="footnotesize")
    c.text((x0, 5.45), "a falling electron, on its way from right to left", pos="right", gap=0)
    for r in (225, 250, 275, 313):
        w = turn(r)[1]
        c.segment((x(w), 4.4), (x(w), 4.52), color="ink", width=0.7)
        c.text((x(w), 4.5), f"{r} pm", pos="above", gap=2, size="footnotesize")
    c.text((x0, 2.75), "a lamp with hydrogen", pos="right", gap=0)
    for w in range(400, 701, 50):
        c.segment((x(w), 1.0), (x(w), 0.88), color="ink", width=0.7)
        c.text((x(w), 0.88), f"{w}", pos="below", gap=2, size="footnotesize")
    c.text((x(725), 0.88), "nm", pos="below", gap=2, size="footnotesize", color=GREY)
