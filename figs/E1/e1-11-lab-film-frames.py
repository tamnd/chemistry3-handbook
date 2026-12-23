"""E1, Chapter 11, fig:led-lab-film-frames. The lab with the film in four frames."""

from _e1 import page, polar
from _e1_11 import LIGHT, box, cross, lamp, phone, words

from chb.figlib import FULL, figure, tint


def eye(c, x, y, r=0.32):
    """An eye that looks to the right, with a piece of film before it."""
    c.circle((x, y), r, color="ink", width=1.0, fill="white")
    c.circle((x + 0.55 * r, y), 0.38 * r, fill="#27272A", color=None)
    box(c, x + 0.5, y - 0.45, x + 0.58, y + 0.45, fill="#BAE6FD", color="#0369A1", width=0.7)


@figure("e1-11-lab-film-frames", size=(FULL, 3.5), kind="apparatus",
        alt="Four frames. 1: an eye with a film before it, a card with a slit half a metre away, and a lamp behind the card. 2: a phone with the card on its screen, half a "
            "metre from the eye. 3: a candle on a plate one metre away, with a lid and a cup of water, the card and the paper are gone, and an adult is there. "
            "4: the sun with a thick cross over it.")
def frames(c):
    page(c, FULL, 3.5)
    for k in range(4):
        x, y = 0.15 + 6.65 * (k % 2), 4.65 - 4.4 * (k // 2)
        c.rounded_rect(x, y, x + 6.5, y + 4.1, 0.15, color="muted", width=0.8)
        c.circle((x + 0.35, y + 3.75), 0.23, fill="ink", color=None)
        c.text((x + 0.35, y + 3.75), str(k + 1), color="white")
    x, y = 0.15, 4.65
    words(c, x + 3.4, y + 3.72, "the lamp, through a slit")
    eye(c, x + 0.75, y + 2.1)
    words(c, x + 0.95, y + 1.3, "film", size="footnotesize")
    box(c, x + 4.0, y + 0.95, x + 4.12, y + 1.95, fill="#27272A")
    box(c, x + 4.0, y + 2.25, x + 4.12, y + 3.25, fill="#27272A")
    words(c, x + 3.85, y + 2.85, ["card", "with slit"], pos="left", size="footnotesize")
    lamp(c, x + 5.35, y + 2.1, 0.75, on=True, colour="#FEF3C7")
    c.arrow((x + 1.5, y + 0.65), (x + 4.0, y + 0.65), color="muted", width=0.9)
    c.arrow((x + 4.0, y + 0.65), (x + 1.5, y + 0.65), color="muted", width=0.9)
    words(c, x + 2.75, y + 0.35, "half a metre", size="footnotesize")
    c.segment((x + 1.45, y + 2.1), (x + 3.95, y + 2.1), color=LIGHT["warm"], width=0.9, dash="dashed")
    x = 6.8
    words(c, x + 3.4, y + 3.72, "a white, a red, a yellow page")
    eye(c, x + 0.75, y + 2.1)
    phone(c, x + 4.9, y + 2.1, 2.5, on=True, screen="white")
    box(c, x + 4.4, y + 1.45, x + 5.4, y + 2.75, fill="#27272A")
    box(c, x + 4.87, y + 1.65, x + 4.93, y + 2.55, fill="white", color=None)
    c.segment((x + 1.45, y + 2.1), (x + 4.1, y + 2.1), color=LIGHT["warm"], width=0.9, dash="dashed")
    c.arrow((x + 1.5, y + 0.65), (x + 4.0, y + 0.65), color="muted", width=0.9)
    c.arrow((x + 4.0, y + 0.65), (x + 1.5, y + 0.65), color="muted", width=0.9)
    words(c, x + 2.75, y + 0.35, "half a metre", size="footnotesize")
    words(c, x + 4.05, y + 2.85, ["card on", "the screen"], pos="left", size="footnotesize")
    x, y = 0.15, 0.25
    words(c, x + 3.4, y + 3.72, "last, the candle, with an adult")
    eye(c, x + 0.75, y + 2.1)
    c.path([(x + 3.45, y + 1.2), (x + 5.15, y + 1.2), (x + 4.95, y + 1.0), (x + 3.65, y + 1.0)], closed=True, color="ink", width=0.9, fill="white")
    box(c, x + 3.95, y + 1.2, x + 4.65, y + 1.6, fill="#F5F5F4")
    c.path([(x + 4.3, y + 1.68), (x + 4.45, y + 1.95), (x + 4.3, y + 2.5), (x + 4.15, y + 1.95)], closed=True, color=LIGHT["warm"], width=0.8, fill="#FCD34D")
    c.segment((x + 1.45, y + 2.1), (x + 4.05, y + 2.1), color=LIGHT["warm"], width=0.9, dash="dashed")
    box(c, x + 5.5, y + 1.9, x + 6.3, y + 2.05, fill="#A1A1AA")
    words(c, x + 5.9, y + 2.35, "lid", size="footnotesize")
    c.path([(x + 5.55, y + 1.55), (x + 5.65, y + 0.85), (x + 6.15, y + 0.85), (x + 6.25, y + 1.55)], color="ink", width=1.0, fill=tint("#0EA5E9", 0.75))
    words(c, x + 5.9, y + 0.55, "water", size="footnotesize")
    c.arrow((x + 1.5, y + 0.65), (x + 4.3, y + 0.65), color="muted", width=0.9)
    c.arrow((x + 4.3, y + 0.65), (x + 1.5, y + 0.65), color="muted", width=0.9)
    words(c, x + 2.9, y + 0.35, "one metre", size="footnotesize")
    x = 6.8
    words(c, x + 3.4, y + 3.72, "never the sun")
    c.circle((x + 3.25, y + 1.9), 0.75, fill="#FCD34D", color=LIGHT["warm"], width=1.0)
    for i in range(12):
        c.segment(polar((x + 3.25, y + 1.9), 30 * i, 0.95), polar((x + 3.25, y + 1.9), 30 * i, 1.3), color=LIGHT["warm"], width=1.5)
    cross(c, x + 3.25, y + 1.9, 1.35, width=4.5)
