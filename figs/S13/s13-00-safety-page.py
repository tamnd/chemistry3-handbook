"""S13, The kit and the safety page, fig:s13-safety-page. Eight rules of the home labs as small pictures."""

from _s13_00 import GLASS, bottle, child, flame, glasses, no, sun
from chb.figlib import FULL, figure, tint

COLOURS = "real"
WORDS = [("no small child,", "no pet"), ("an adult", "blows it up"), ("count the pieces,", "before and after"), ("glasses on, when", "the box says so"),
         ("never at the Sun,", "never at a laser"), ("no flame,", "no gas burner"), ("no other", "cleaning product"), ("two numbers", "on the wall")]


@figure("s13-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person with a balloon. Ten coins in two rows and a check mark. Safety glasses. A box "
            "with a slit that looks at the Sun, crossed out. A candle, crossed out. A bottle of a cleaning product, crossed out. A sheet with a telephone "
            "number of the poison centre and the emergency number.")
def eight(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for i, ((x, y), (a, b)) in enumerate(zip(at, WORDS, strict=True)):
        c.text((x, y - 0.55), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 0.98), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    child(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    c.circle((x - 0.62, y + 0.45), 0.36, fill="#F1D3B8", color=GLASS, width=1.2)
    c.polygon([(x - 0.95, y + 0.05), (x - 0.3, y + 0.05), (x - 0.2, y - 0.8), (x - 1.05, y - 0.8)], fill=tint("#5B8DB8", 0.6), color=GLASS, width=1.2)
    c.segment((x - 0.35, y - 0.1), (x + 0.12, y + 0.28), color=GLASS, width=1.6)
    c.segment((x - 0.27, y + 0.36), (x + 0.2, y + 0.36), color="#BE123C", width=2.0)
    c.circle((x + 0.68, y + 0.36), 0.5, fill=tint("#BE123C", 0.55), color="#BE123C", width=1.2)

    x, y = mid[2]
    for k in range(10):
        c.circle((x - 1.2 + 0.36 * (k % 5), y + 0.25 - 0.45 * (k // 5)), 0.15, fill="#E8B04A", color="#8A5A12", width=0.9)
    c.path([(x + 0.75, y), (x + 0.98, y - 0.28), (x + 1.4, y + 0.4)], color="#15803D", width=2.2)

    glasses(c, *mid[3])

    x, y = mid[4]
    c.polygon([(x - 0.95, y - 0.65), (x + 0.1, y - 0.65), (x + 0.1, y - 0.1), (x - 0.95, y - 0.1)], fill="white", color=GLASS, width=1.2)
    c.segment((x + 0.1, y - 0.28), (x + 0.1, y - 0.46), color="ink", width=2.4)
    sun(c, x + 0.42, y + 0.42, 0.27)
    no(c, x, y)

    x, y = mid[5]
    flame(c, x, y)
    no(c, x, y)

    x, y = mid[6]
    bottle(c, x, y - 0.75)
    for dy in (-0.48, -0.28, -0.08):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=GLASS, width=0.8)
    no(c, x, y)

    x, y = mid[7]
    c.polygon([(x - 1.15, y - 0.8), (x + 1.15, y - 0.8), (x + 1.15, y + 0.95), (x - 1.15, y + 0.95)], fill="white", color=GLASS, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.45)
