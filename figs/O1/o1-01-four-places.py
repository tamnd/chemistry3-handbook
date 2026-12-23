"""O1, Chapter 1, fig:car-four-places. Oxygen, nitrogen and carbon: the pairs that an atom keeps and the bonds that it gives."""

from _o1_01 import CENTRE, STRUT, WRONG, page, ray

from chb.figlib import FULL, figure

ATOMS = (("O", "oxygen", 6, (0, 180), (90, 270)), ("N", "nitrogen", 5, (0, 180, 270), (90,)), ("C", "carbon", 4, (0, 90, 180, 270), ()))


def pair(c, p, deg, colour=WRONG, r=0.27, apart=0.085):
    """The two dots of a lone pair beside a letter."""
    m = ray(p, deg, r)
    for s in (-1, 1):
        c.circle(ray(m, deg + 90, s * apart), 0.048, n=20, fill=colour, color=None)


@figure("o1-01-four-places", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three columns. Oxygen has six outer electrons, two bonds and two lone pairs, and in a chain it has no place left. Nitrogen has five, "
            "three bonds and one lone pair, and one place is left on each atom of a chain. Carbon has four, four bonds and no lone pair, and two "
            "places are left on each atom of a chain.")
def four_places(c):
    page(c, FULL, 2.75)
    for k, (sym, name, outer, bonds, pairs) in enumerate(ATOMS):
        assert outer == len(bonds) + 2 * len(pairs) and len(bonds) + len(pairs) == 4 and outer + len(bonds) == 8
        x = 3.75 + 4.0 * k
        c.text((x, 6.65), STRUT + rf"\textbf{{{name}}}")
        p = (x, 5.35)
        for d in bonds:
            c.segment(ray(p, d, 0.25), ray(p, d, 0.72), width=1.3)
            c.circle(ray(p, d, 0.82), 0.1, n=24, fill="white", color=CENTRE, width=1.1)
        for d in pairs:
            pair(c, p, d)
        c.text(p, rf"\textbf{{{sym}}}")
        c.text((x, 3.98), STRUT + str(outer))
        c.text((x, 3.48), STRUT + str(len(pairs)), color=WRONG)
        c.text((x, 2.98), STRUT + str(len(bonds)), color=CENTRE)
        up = [d for d in bonds if d in (90, 270)]
        for j in range(3):
            q = (x + 0.95 * (j - 1), 1.75)
            c.segment(ray(q, 180, 0.76 if j else 0.6), ray(q, 180, 0.19), width=1.3)
            if j == 2:
                c.segment(ray(q, 0, 0.19), ray(q, 0, 0.6), width=1.3)
            for d in up:
                c.segment(ray(q, d, 0.21), ray(q, d, 0.46), width=1.3)
                c.circle(ray(q, d, 0.55), 0.09, n=24, fill="white", color=CENTRE, width=1.1)
            for d in pairs:
                pair(c, q, d, r=0.24, apart=0.07)
            c.text(q, rf"\textbf{{{sym}}}")
        c.text((x, 0.72), STRUT + ("no place left", "1 place left on each", "2 places left on each")[len(up)], color=CENTRE)
    for y, words, colour in ((5.35, "one atom", "mutedtext"), (3.98, "outer electrons", "ink"), (3.48, "lone pairs", WRONG), (2.98, "bonds", CENTRE),
                             (1.75, "in a chain", "mutedtext")):
        c.text((0.1, y), STRUT + words, pos="right", gap=0, color=colour)
    c.segment((0.1, 4.3), (13.3, 4.3), color="light", width=0.8)
    c.segment((0.1, 2.66), (13.3, 2.66), color="light", width=0.8)
    c.circle((0.25, 0.22), 0.1, n=24, fill="white", color=CENTRE, width=1.1)
    c.text((0.45, 0.22), STRUT + "a place for another atom", pos="right", gap=0, color="mutedtext")
