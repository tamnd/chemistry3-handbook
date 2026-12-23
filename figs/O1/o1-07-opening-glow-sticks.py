"""O1, Chapter 7, fig:hil-opening. Two glow sticks, one in warm water and one in ice water, after a minute and the next morning. A drawing."""

from _o1_07 import page

from chb.figlib import FULL, figure

COLOURS = "real"
NIGHT, GLOW = (0x1B, 0x25, 0x38), (0xC8, 0xF0, 0x3C)


def mix(a, b, k):
    """The colour that is k of b and the rest a."""
    return "#" + "".join(f"{round(x + k * (y - x)):02X}" for x, y in zip(a, b, strict=True))


def glass(c, x, y, light, ice):
    """A glass with water and a stick that gives `light`, from 0 to 1."""
    for n in range(8, 0, -1):                                 # the light around the stick, weaker from ring to ring
        r = 0.055 * n
        c.rounded_rect(x - 0.13 - r, y + 0.35 - r, x + 0.13 + r, y + 2.35 + r, 0.12 + r, color=None, fill=mix(NIGHT, GLOW, 0.5 * light * (1 - n / 9) ** 1.5))
    c.rounded_rect(x - 0.13, y + 0.35, x + 0.13, y + 2.35, 0.12, color="#E5E7EB", width=0.5, fill=mix((0x9A, 0xA3, 0xA0), GLOW, light ** 0.7 if light else 0))
    c.segment((x - 0.8, y + 1.85), (x + 0.8, y + 1.85), color="#9CC5E8", width=0.8)
    c.path([(x - 0.92, y + 2.3), (x - 0.78, y + 0.08), (x + 0.78, y + 0.08), (x + 0.92, y + 2.3)], color="#E5E7EB", width=1.2)
    if ice:
        for dx, dy, t in ((-0.52, 1.72, 0.1), (0.5, 1.75, -0.08), (-0.45, 1.3, -0.1), (0.42, 1.28, 0.12)):
            a, b = 0.17, t * 0.17 / 0.3
            c.polygon([(x + dx - a - b, y + dy - a + b), (x + dx + a - b, y + dy - a - b), (x + dx + a + b, y + dy + a - b),
                       (x + dx - a + b, y + dy + a + b)], fill=mix(NIGHT, (0xDD, 0xEE, 0xFA), 0.62), color="#DDEEFA", width=0.6)


@figure("o1-07-opening-glow-sticks", size=(FULL, 3.0), kind="drawing",
        alt="Four drawings in the dark. After a minute the glow stick in warm water is bright and the one in ice water is dim. The next morning the stick from the "
            "warm water is dark, and the one in ice water still glows dimly.")
def sticks(c):
    page(c, FULL, 3.0)
    for y, words, warm, cold in ((3.65, ("after", "a minute"), 1.0, 0.3), (0.1, ("the next", "morning"), 0.0, 0.2)):
        c.rounded_rect(2.2, y, 13.3, y + 3.0, 0.1, color=None, fill=mix(NIGHT, NIGHT, 0))
        for k, t in enumerate(words):
            c.text((0.1, y + 1.7 - 0.45 * k), t, pos="right", gap=0)
        glass(c, 4.95, y + 0.12, warm, False)
        glass(c, 10.55, y + 0.12, cold, True)
    c.text((4.95, 7.0), "in warm water", pos="center")
    c.text((10.55, 7.0), "in ice water", pos="center")
