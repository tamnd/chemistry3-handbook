"""O1, Chapter 13, fig:oxy-hydrogens. The step in which C=O forms: a base takes the proton of carbon, the pair of C-H moves in, and the pair
between oxygen and the metal goes to the metal. The mechanism check knows no metals, so this drawing is made by hand, and it counts itself."""

from _o1_13 import IN, OUT, arrow, ball, bent, lines, page, star, words

from chb.figlib import FULL, figure

H = 2.15
RED = "#C8102E"
BEFORE, AFTER = 6, 4                 # the oxidation number of chromium: it takes both electrons of one pair
assert BEFORE - AFTER == 2


def dots(c, x, y, tall=True):
    for s in (-0.07, 0.07):
        c.circle((x, y + s) if tall else (x + s, y), 0.034, fill="ink", color=None)


@figure("o1-13-where-the-hydrogens-go", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="On the left: a carbon atom with two groups R, one hydrogen atom and an oxygen atom, and a chromium atom with the number plus 6 on this oxygen atom. A base with a lone pair "
            "stands beside the hydrogen atom. Three arrows: from the base to the hydrogen atom, from the bond between carbon and hydrogen to the bond between carbon and oxygen, and from the bond "
            "between oxygen and chromium to chromium. On the right: the base with the proton, a ketone, and chromium with the number plus 4.")
def hydrogens(c):
    page(c, FULL, H)
    x, y = 3.0, 2.1
    _, _, h, o = star(c, (x, y), ((150, "R", 1, "ink"), (210, "R", 1, "ink"), (90, "H", 1, OUT), (0, "O", 1, RED)), bond=1.15)
    c.segment((o[0] + 0.21, y), (o[0] + 1.0, y), color="ink", width=0.9)
    m = (o[0] + 1.42, y)
    ball(c, m, 0.42, "#6B7280", "Cr")
    words(c, m[0], y - 0.75, f"$+{BEFORE}$", OUT)
    words(c, 1.15, 3.95, "$\\mathrm{B}$", IN)
    dots(c, 1.42, 3.95)
    words(c, 0.95, 4.5, "the base", "mutedtext")
    bent(c, (1.55, 3.98), (h[0] - 0.08, h[1] + 0.26), 0.32)
    bent(c, (x + 0.08, y + 0.6), (x + 0.6, y + 0.1), 0.24)
    bent(c, (o[0] + 0.62, y + 0.08), (m[0] - 0.12, y + 0.48), 0.32)
    arrow(c, (6.6, y), (7.7, y))
    words(c, 8.45, y, "$\\mathrm{HB^+}$", IN)
    words(c, 9.05, y, "$+$")
    star(c, (10.4, y), ((150, "R", 1, "ink"), (210, "R", 1, "ink"), (0, "O", 2, RED)), bond=0.98)
    words(c, 11.85, y, "$+$")
    ball(c, (12.65, y), 0.42, "#6B7280", "Cr")
    dots(c, 12.65, y + 0.55, False)
    words(c, 12.65, y - 0.75, f"$+{AFTER}$", IN)
    lines(c, 10.4, 0.5, ["the double bond has the pair of C-H"], "mutedtext")
    lines(c, 3.6, 0.5, ["the hydrogen atom on carbon goes as a proton"], "mutedtext")
