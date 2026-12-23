"""S14, Chapter 8, fig:met-check-which-is-metal. A salt, a metal and a substance with molecules, without their names."""

from _s14_08 import MARK, STRUT, core, electron, ion, packed, page, pool, tint

from chb.figlib import FILL, FULL, figure


@figure("s14-08-check-which-is-metal", size=(FULL, 2.2), kind="particles",
        alt="Three layers. In A red balls with a plus and blue balls with a minus take turns. In B equal red cores with a plus stand in rows, with single small electrons "
            "at random places between all of them. In C each two red cores have two electrons between them, and the pairs stand apart.")
def check_which_is_metal(c):
    page(c, FULL, 2.2)
    for i in range(4):
        for j in range(4):
            plus = (i + j) % 2 == 0
            ion(c, 0.75 + 0.92 * j, 1.35 + 0.92 * i, plus, 0.28 if plus else 0.42)
    pool(c, (4.75, 0.95, 8.75, 4.7), packed(5.3, 1.45, 4, 3, 1.1), 12, r=0.27, re=0.1, seed=9)
    for x, y in ((9.75, 1.4), (11.75, 1.4), (10.35, 2.85), (12.3, 2.85), (9.75, 4.3), (11.75, 4.3)):
        c.rounded_rect(x - 0.42, y - 0.42, x + 1.12 - 0.2, y + 0.42, 0.42, fill=tint(MARK, 0.86), color=None, layer=FILL)
        for s in (0, 1):
            core(c, (x + 0.5 * s, y), r=0.18)
            electron(c, x + 0.25, y - 0.12 + 0.24 * s, 0.085)
    for x, name in ((2.13, "A"), (6.75, "B"), (11.2, "C")):
        c.text((x, 0.4), STRUT + name)
