"""O2, Chapter 12, fig:amn-judge-three. Three drawings of an ion of nitrogen for a problem. Two of them are wrong."""

from _o2_12 import bond, dots, mole, page, panel, tag, words

from chb.figlib import FULL, figure

H = 2.1


@figure("o2-12-problem-judge-three-salts", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings, each with a chloride ion. A: a benzene ring with NH3, a plus and also a lone pair at the nitrogen atom. B: ethanamide with C=O and NH3 with a plus. C: a nitrogen atom with three methyl "
            "groups, one hydrogen atom and a plus.")
def judge(c):
    page(c, FULL, H)
    for k, x in enumerate((0.1, 4.6, 9.1)):
        panel(c, x, 0.75, x + 4.26, 5.2, "muted", 0.98)
        tag(c, x + 2.13, 0.35, "ABC"[k])
        words(c, x + 3.6, 2.9, r"$\mathrm{Cl^-}$")
    d = mole(c, "anilinium", 1.75, 2.95, 0.75, color="ink")
    n = max(range(1, 8), key=lambda i: d.atom(i)[1])
    dots(c, d.atom(n), (d.atom(n)[0] + 1, d.atom(n)[1]), 0.36, "ink")
    p = (6.0, 2.75)
    bond(c, p, (5.35, 2.37))
    bond(c, p, (6.0, 3.4), 2)
    words(c, 6.0, 3.65, r"$\mathrm{O}$")
    bond(c, p, (6.5, 2.46))
    words(c, 6.62, 2.3, r"$\mathrm{NH_3}$", pos="right")
    words(c, 6.95, 2.72, r"$+$")
    mole(c, "trimethylammonium", 10.75, 2.95, 0.85, color="ink")
