"""T4, Chapter 1, summary. The chapter in six pictures."""

from _t4_01 import FULL, GREY, MAUVE, NITROGEN, arrow, barrel, cloth, drum, field, figure, page, panel, paper, person, powder, ring, words

COLOURS = "real"
H = 3.0


@figure("t4-01-summary-tar-to-colour", size=(FULL, H), kind="drawing",
        alt="Six cards. A waste: a barrel of tar. A ring: aniline. A buyer: a person and a violet cloth. A patent: a sealed page. A hall: a small and a large vessel. A field: rows of indigo plants and an arrow down.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(("a waste", "a ring", "a buyer", "a patent", "a hall", "a field")):
        x, y = 2.25 + 4.48 * (k % 3), 3.95 if k < 3 else 0.15
        panel(c, x - 2.1, y, x + 2.1, y + 3.5, name)
        b = y + 0.35
        if k == 0:
            barrel(c, x, b, 2.2)
        elif k == 1:
            ring(c, x, b + 1.0, 0.65, groups=[(0, r"$\mathrm{NH_2}$")], group=NITROGEN, width=1.3)
        elif k == 2:
            cloth(c, x - 1.2, b + 0.15, 1.6, 2.2, folds=5)
            person(c, x + 1.0, b, 2.0)
        elif k == 3:
            paper(c, x, b + 1.15, 2.1)
        elif k == 4:
            drum(c, x - 1.2, b, 0.12, 0.12, MAUVE, 0.4, 0.8)
            drum(c, x + 0.4, b, 2.2, 2.3, MAUVE, 0.55)
        else:
            field(c, x - 1.6, b + 0.2, x + 0.5, b + 2.2, 5)
            arrow(c, [(x + 1.2, b + 2.1), (x + 1.2, b + 0.3)], colour=GREY, width=3.0)
