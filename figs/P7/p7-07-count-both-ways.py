"""P7, Chapter 7, fig:btv-count-both-ways. A fast and a slow electrode at rest, watched for the same time."""

from _p7 import METAL, OXIDIZED, REDUCED, STRUT, electron, liquid, meter, page, plate

from chb.figlib import FULL, figure

COUNTS = (("fast electrode", 7), ("slow electrode", 1))


@figure("p7-07-count-both-ways", size=(FULL, 2.9), kind="particles",
        alt="Two borders between a metal and water. At the fast electrode seven arrows go from the metal to the water and seven come back. At the slow "
            "electrode there is one arrow each way. The meter of each electrode shows zero.")
def count(c):
    page(c, FULL, 2.9)
    for k, (name, n) in enumerate(COUNTS):
        x0 = 0.3 + 6.8 * k
        border = x0 + 2.6
        plate(c, x0, 1.35, border, 5.1, METAL)
        liquid(c, border, 1.35, x0 + 6.0, 5.1)
        c.path([(x0 + 1.0, 5.1), (x0 + 1.0, 6.2), (x0 + 1.6, 6.2)], width=1.0)
        meter(c, x0 + 2.05, 6.2, 0.42, "0")
        c.text((x0 + 2.65, 6.2), STRUT + r"\textbf{" + name + "}", pos="right", gap=0)
        high, step = 4.85, 0.25
        first = (2 * 7 - 2 * n) // 2
        for m in range(2 * n):
            y, out = high - step * (first + m), m % 2 == 0
            electron(c, border - 0.55 if out else border - 1.05, y, 0.11)
            if out:
                c.arrow((border - 0.4, y), (border + 1.5, y), color=REDUCED, width=1.0, dash="dashed")
            else:
                c.arrow((border + 1.9, y), (border - 0.9, y), color=OXIDIZED, width=1.0)
        c.text((x0 + 3.0, 0.85), STRUT + f"out of the metal: {n}", pos="center", color=REDUCED)
        c.text((x0 + 3.0, 0.4), STRUT + f"into the metal: {n}", pos="center", color=OXIDIZED)
        c.text((x0 + 0.2, 1.65), STRUT + "metal", pos="right", gap=0)
        c.text((x0 + 5.8, 1.65), STRUT + "water", pos="left", gap=0)
