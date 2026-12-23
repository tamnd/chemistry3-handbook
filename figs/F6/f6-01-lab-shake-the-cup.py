"""F6, Chapter 1, fig:fcm-lab-cup. Large and small beans in a cup before and after the shaking. What we expect, not what we saw."""

from _f6_01 import FULL, GREEN, GREY, SOURCE, figure, page, say, tint

from chb.figlib import particles

# the sizes for a vessel 3 cm wide: a soybean of 7 mm and a mung bean of 4.5 mm; about 11 cubic centimetres stand 16 mm high in it
BIG, SMALL, WIDTH = 0.39, 0.25, 3.35
SAND = "#A8895B"


def cup(c, x, y, w, h):
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=GREY, width=1.8)
    c.polygon([(x - w / 2 - 0.3, y - 0.14), (x + w / 2 + 0.3, y - 0.14), (x + w / 2 + 0.3, y - 0.02), (x - w / 2 - 0.3, y - 0.02)], color=GREY, fill="light", width=0.8)


def bean(c, x, y, r, colour):
    c.circle((x, y), r, n=28, color=colour, fill=tint(colour, 0.45), width=0.8)


@figure("f6-01-lab-shake-the-cup", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left a narrow vessel with large green and small brown beans mixed, about three beans high. Middle a close look: a small brown bean falls into a gap between two large ones. Right the same "
            "vessel after the shaking, with the small beans below and the large ones on top.")
def shake(c):
    page(c, FULL, 2.0)
    n, m = 5, 13
    mixed = [BIG if k % 4 == 1 else SMALL for k in range(n + m)]
    assert mixed.count(BIG) == n
    for x, radii, words in ((2.05, mixed, "before"), (11.4, None, "after the shaking")):
        cup(c, x, 0.95, WIDTH, 3.4)
        a, b = x - WIDTH / 2 + 0.03, x + WIDTH / 2 - 0.03
        if radii:
            for (u, v), r in zip(particles.pour(radii, a, b, 0.98, seed=5)[0], radii, strict=True):
                bean(c, u, v, r, GREEN if r == BIG else SAND)
        else:
            low, top = particles.pour([SMALL] * m, a, b, 0.98, seed=5)      # pour() has no order, so each size has its own layer
            step = (b - a - 2 * BIG) / 3
            row = [(a + BIG + k * step, top + BIG) for k in range(4)]
            high = [*row, (row[1][0] + step / 2, top + BIG + (4 * BIG ** 2 - step ** 2 / 4) ** 0.5)]
            assert len(high) == n and step >= 2 * BIG
            assert max(v for _, v in low) < min(v for _, v in high)
            for places, r, colour in ((low, SMALL, SAND), (high, BIG, GREEN)):
                for u, v in places:
                    bean(c, u, v, r, colour)
        say(c, x, 0.35, words)
    x, y = 6.7, 2.7
    c.circle((x, y), 1.65, color=SOURCE, fill="white", width=1.4)
    for u, v in ((-0.78, -0.1), (0.72, -0.05), (0.0, -0.95), (-0.35, 0.95)):
        bean(c, x + u, y + v, 0.52, GREEN)
    bean(c, x + 0.42, y + 0.98, 0.24, SAND)
    c.arrow((x + 0.32, y + 0.68), (x + 0.03, y - 0.02), color=SOURCE, width=1.8)
    say(c, x, 0.35, "a small one falls into the gap", color=SOURCE)
    c.arrow((4.2, 2.7), (4.9, 2.7), color=GREY, width=1.4)
    c.arrow((8.5, 2.7), (9.2, 2.7), color=GREY, width=1.4)
