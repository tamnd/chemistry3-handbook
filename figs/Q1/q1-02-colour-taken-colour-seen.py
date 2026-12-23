"""Q1, Chapter 2, fig:box-colour-taken-colour-seen. White light, the band that each dye takes out of it, and the colour that is left."""

from _q1_02 import DYES, FULL, GREY, INK, LOOKS, SEEN, light, math, page, text

from chb.figlib import FILL, figure

COLOURS = "real"
H = 2.5
LO, HI, X0, X1 = 390.0, 790.0, 1.9, 9.6
WIDTH = 28.0                                                   # nm, invented


def at(w):
    return X0 + (X1 - X0) * (w - LO) / (HI - LO)


def dim(colour, k):
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * k):02X}" for i in (1, 3, 5))


@figure("q1-02-colour-taken-colour-seen", size=(FULL, H), kind="spectrum",
        alt="Four strips of the spectrum from 390 to 790 nanometres, each with a dark band at the light that the dye takes: 423 in the violet, 557 in the green, 650 in the red and 758 beyond the red. Beside each strip a "
            "patch has the colour that is left: yellow, purple, blue-green, nearly pale.")
def taken(c):
    page(c, FULL, H)
    for i, ((n, m), col, name) in enumerate(zip(DYES, SEEN, LOOKS)):
        y = 4.75 - 1.1 * i
        steps = 160
        for k in range(steps):
            a, b = LO + (HI - LO) * k / steps, LO + (HI - LO) * (k + 1) / steps
            w = (a + b) / 2
            left = 1 - 0.97 * math.exp(-((w - m) / WIDTH) ** 2)
            c.path([(at(a), y), (at(b) + 0.012, y), (at(b) + 0.012, y + 0.72), (at(a), y + 0.72)], closed=True, color=None, fill=dim(light(w), left), layer=FILL)
        text(c, 1.75, y + 0.36, f"{n - 3} C", INK, "left", gap=1)
        c.segment((at(m), y - 0.05), (at(m), y - 0.17), color=INK, width=1.0)
        c.rounded_rect(10.2, y + 0.06, 11.2, y + 0.66, 0.1, color=GREY, fill=col, width=0.6)
        text(c, 11.35, y + 0.36, name, INK, "right", gap=1)
    for w in (400, 500, 600, 700):
        c.segment((at(w), 1.1), (at(w), 1.0), color=INK, width=0.6)
        text(c, at(w), 1.0, str(w), INK, "below", gap=2)
    text(c, at(590), 0.3, "wavelength in nm", INK)
    text(c, 11.3, 5.95, "what you see", INK)
    text(c, at(590), 5.95, "what is left of white light", INK)
