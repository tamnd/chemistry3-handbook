"""O2, Chapter 9, fig:bnz-imidazole. Imidazole, and the same ring with one more proton in two drawings."""

from _o2_09 import PAIR, WRONG, both, charge, lying, out, page, panel, resonance, sticks, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-09-imidazole-between-two", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, imidazole. One nitrogen atom has a hydrogen atom, the other one a lone pair that points outwards. A proton comes, and on the right stand two drawings of the ion with a "
            "double-headed arrow. Both nitrogen atoms have a hydrogen atom, and the plus charge is once at the right and once at the left one.")
def imidazole(c):
    page(c, FULL, H)
    y, b = 2.15, 1.0
    p = sticks(c, 2.0, y, 5, (0, 2), {1: "N", 4: "N"}, b, width=1.3, colours={1: PAIR})
    out(c, p[4], (2.0, y), "H", 0.45, cut=0.2)
    d = p[1] - (2.0, y)
    lying(c, *(p[1] + 0.2 * d / (d @ d) ** 0.5), 0.85, 0.6, up=d)
    both(c, (4.15, y), 1.2)
    words(c, 4.75, y + 0.38, r"$+\,\mathrm{H^+}$", WRONG)
    words(c, 4.75, y - 0.4, "$6.95$", "muted")
    panel(c, 5.75, 0.55, 13.3, 4.2)
    for x, d, plus in ((7.65, (0, 2), 1), (11.4, (4, 2), 4)):
        p = sticks(c, x, y, 5, d, {1: "N", 4: "N"}, b, width=1.3)
        out(c, p[1], (x, y), "H", 0.45, WRONG, cut=0.2)
        out(c, p[4], (x, y), "H", 0.45, cut=0.2)
        s = 1 if plus == 1 else -1
        charge(c, p[plus][0] + 0.12 * s, p[plus][1] - 0.42, "+")
    resonance(c, 9.07, y, 0.9, width=1.4)
