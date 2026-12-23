"""S15, Chapter 11, fig:bur-one-acid-or-two. Three units of HCl and three units of H2SO4, each H+ with its OH-."""

from _s15 import GREY, page
from _s15_11 import MARK, ion, words

from chb.figlib import FULL, figure, tint


def unit(c, x, y, acid):
    """One unit of an acid: the rest in a frame, and its H+ under it, each with an OH-."""
    n = 1 if acid == "HCl" else 2
    c.rounded_rect(x - 0.62, y - 0.27, x + 0.62, y + 0.27, 0.1, color=GREY, width=0.9, fill=tint(GREY, 0.88))
    c.label((x, y), r"\mathrm{Cl^-}" if n == 1 else r"\mathrm{SO_4^{2-}}", pos="center")
    for i in range(n):
        u = x + (i - (n - 1) / 2) * 1.12
        c.segment((u, y - 0.9), (u, y - 1.7), color=MARK, width=1.0)
        ion(c, u, y - 0.72, "H+", 0.3)
        ion(c, u, y - 1.7, "OH-", 0.27)


@figure("s15-11-one-acid-or-two", size=(FULL, 2.5), kind="particles",
        alt="On the left are three units of HCl. Each has a chloride ion in a frame and one H+ under it, and each H+ has one OH-. Together three OH-. On the right are three units of H2SO4. Each has a sulfate ion in a frame and two H+ under it, and each H+ has one OH-. Together six OH-.")
def f(c):
    page(c, FULL, 2.5)
    for xs, acid, name, end in (((0.95, 2.55, 4.15), "HCl", r"3 units of HCl", "3 OH$^-$ are enough"), ((6.65, 9.1, 11.55), "H2SO4", r"3 units of H$_2$SO$_4$", "6 OH$^-$ are needed")):
        words(c, xs[1], 5.85, name)
        for x in xs:
            unit(c, x, 4.9, acid)
        words(c, xs[1], 2.05, end, color=MARK)
        c.brace((xs[2] + (0.7 if acid == "HCl" else 1.15), 2.75), (xs[0] - (0.7 if acid == "HCl" else 1.15), 2.75))
    c.segment((5.0, 0.95), (5.0, 6.1), color="light", width=0.8)
    words(c, 2.55, 1.05, ["HCl + NaOH", r"$\rightarrow$ NaCl + H$_2$O"])
    words(c, 9.1, 1.05, [r"H$_2$SO$_4$ + 2 NaOH", r"$\rightarrow$ Na$_2$SO$_4$ + 2 H$_2$O"])
