"""S14, The kit and the safety page, fig:s14-safety-page. Ten rules of the home labs as small pictures."""

from _s14 import page
from _s14_00 import GLASS, bottle, child, cup, drop, flame, glasses, no, sun

from chb.figlib import FULL, figure, tint

COLOURS = "real"
H = 2.95
WORDS = [("no small child,", "no pet"), ("an adult", "blows it up"), ("count the pieces,", "before and after"), ("glasses on, when", "the box says so"),
         ("never at the Sun,", "never at a laser"), ("no flame,", "no gas burner"), ("no cleaning", "product"), ("no eating,", "no drinking"),
         ("oily paper:", "wet, bag, bin"), ("two numbers", "on the wall")]


@figure("s14-00-safety-page", size=(FULL, H), kind="drawing",
        alt="Ten small pictures. A small child, crossed out. A large person with a balloon. Ten coins in two rows and a check mark. Safety glasses. A film in front of "
            "the Sun, crossed out. A candle, crossed out. A bottle of a cleaning product, crossed out. A cup with a spoon, crossed out. A closed bag with wet "
            "paper and a drop of oil on it. A sheet with a telephone number of the poison centre and the emergency number.")
def ten(c):
    page(c, FULL, H)
    at = [(1.37 + 2.68 * (i % 5), 5.05 - 3.65 * (i // 5)) for i in range(10)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.35), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 0.78), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 1.1) for x, y in at]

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
        c.circle((x - 1.05 + 0.34 * (k % 5), y + 0.25 - 0.45 * (k // 5)), 0.14, fill="#E8B04A", color="#8A5A12", width=0.9)
    c.path([(x + 0.68, y), (x + 0.86, y - 0.28), (x + 1.2, y + 0.4)], color="#15803D", width=2.2)

    x, y = mid[3]
    glasses(c, x, y)

    x, y = mid[4]
    c.polygon([(x - 0.6, y - 0.7), (x - 0.25, y - 0.5), (x - 0.25, y + 0.35), (x - 0.6, y + 0.15)], fill=tint("#5B8DB8", 0.75), color=GLASS, width=1.2)
    for k in range(1, 5):
        u = x - 0.6 + 0.07 * k
        c.segment((u, y - 0.7 + 0.04 * k), (u, y + 0.15 + 0.04 * k), color=GLASS, width=0.4)
    sun(c, x + 0.36, y + 0.32, 0.25)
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
    cup(c, x, y - 0.65)
    no(c, x, y)

    x, y = mid[8]
    c.path([(x - 0.75, y - 0.8), (x + 0.75, y - 0.8), (x + 0.82, y + 0.1), (x + 0.16, y + 0.5), (x + 0.42, y + 0.95), (x - 0.42, y + 0.95), (x - 0.16, y + 0.5),
            (x - 0.82, y + 0.1)], closed=True, fill=tint("#5B8DB8", 0.82), color=GLASS, width=1.3)
    c.segment((x - 0.22, y + 0.5), (x + 0.22, y + 0.5), color="#BE123C", width=2.2)
    c.polygon([(x - 0.5, y - 0.6), (x + 0.45, y - 0.62), (x + 0.55, y + 0.0), (x - 0.42, y + 0.05)], fill="white", color=GLASS, width=0.9)
    drop(c, x, y - 0.36, 0.13)

    x, y = mid[9]
    c.polygon([(x - 1.12, y - 0.8), (x + 1.12, y - 0.8), (x + 1.12, y + 0.95), (x - 1.12, y + 0.95)], fill="white", color=GLASS, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
