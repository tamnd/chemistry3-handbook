"""F4, Chapter 5, fig:ske-five-bonds. Four drawings with a carbon that has five bonds, and a repair of each."""

from _f4_skel import BOND, MINUS, bonds, cross, hexagon, hook, page, ray, zigzag

from chb.figlib import FULL, elements, figure

RED = elements.word_colour("O")
RING = [(k, (k + 1) % 6, *((2, 1) if k % 2 == 0 else ())) for k in range(6)]


def count(pairs, n):
    """The bonds at atom n of a drawing by hand."""
    return sum((more[0] if more else 1) for a, b, *more in pairs if n in (a, b))


def ring(c, p, wrong):
    at = hexagon(p)
    at += [ray(at[0], 50), ray(at[0], 130)] if wrong else [ray(at[0], 90), ray(at[1], 150)]
    pairs = RING + ([(0, 6), (0, 7)] if wrong else [(0, 6), (1, 7)])
    bonds(c, at, pairs)
    return at[0], count(pairs, 0)


def star(c, p, wrong):
    at = [(x, y + 0.36) for x, y in zigzag((p[0] - 1.25, p[1]), 5, up=False)]
    m = at[2]
    at += [ray(m, d) for d in ((70, 110) if wrong else (90,))] + [ray(m, 270)]
    pairs = [(k, k + 1) for k in range(4)] + [(2, k) for k in range(5, len(at))]
    bonds(c, at, pairs)
    return m, count(pairs, 2)


def letters(c, p, wrong):
    at = zigzag((p[0] - 1.25, p[1] - 0.18), 5)
    m = at[2]
    for a, b in ((0, 1), (3, 4)):
        bonds(c, at, [(a, b)])
    for a, side in ((1, -1), (3, 1)):
        q = (m[0] + side * 0.27, m[1] + 0.13)
        c.segment(at[a], q, width=1.0)
    c.label((m[0] + 0.07, m[1] - 0.03), r"\mathrm{CH_3}" if wrong else r"\mathrm{CH_2}", pos="center")
    return m, 2 + (3 if wrong else 2)


def carbonyl(c, p, wrong):
    at = zigzag((p[0] - 1.25, p[1] - 0.2), 5, up=False)
    m = at[2]
    at.append(ray(m, 90 if not wrong else 65, BOND * 0.78))
    if wrong:
        at.append(ray(m, 125))
    pairs = [(k, k + 1) for k in range(4)] + [(2, 5, 2, 0)] + ([(2, 6)] if wrong else [])
    bonds(c, at, pairs)
    c.label(ray(m, 90 if not wrong else 65, BOND * 0.78 + 0.2), r"\mathrm{O}", pos="center", color=RED)
    return m, count(pairs, 2)


FOUR = (ring, star, letters, carbonyl)


@figure("f4-05-five-bonds", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four faulty drawings above, each with a ring around a carbon that has too many bonds, and a repair of each below. A ring with "
            "three double lines and two branches on one corner; a corner with too many lines; the letters CH3 in the middle of a chain; "
            "a double line to O at a corner that has three more lines.")
def five_bonds(c):
    page(c, FULL, 3.0)
    for k, draw in enumerate(FOUR):
        x = 1.75 + 3.32 * k
        m, n = draw(c, (x, 5.75), True)
        assert n > 4, (draw, n)
        wide = draw is letters
        c.circle((m[0] + 0.07 * wide, m[1]), 0.42 if wide else 0.3, n=50, color=MINUS, width=1.2)
        c.text((x, 4.35), r"\strut " + f"{n} bonds", color=MINUS)
        cross(c, x - 0.95, 4.37, r=0.1)
        m, n = draw(c, (x, 2.25), False)
        assert n <= 4, (draw, n)
        hook(c, x - 0.95, 0.77, r=0.13)
        c.text((x, 0.75), r"\strut " + f"{n} bonds")
