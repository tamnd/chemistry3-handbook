"""A2, Chapter 11, fig:noe-three-views. One signal is silent and another one grows; two protons side by side; the sixth power."""

from _a2_11 import FULL, GREY, NOE, PROTON, Sheet, between, cross, elements, figure, frames, page, words


@figure("a2-11-three-views-near", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a spectrum with three lines, and below it the same spectrum with a cross where the first line was; "
            "the second line has grown a little and the third one has not. What the particles do: two hydrogen atoms on two different "
            "carbon atoms, near each other, with a dotted arrow between them. What you write: the rate goes as 1 over r to the sixth; "
            "two times as far is 64 times weaker.")
def views(c):
    page(c, FULL, 2.9)
    (x, a, b), (y, _, _), (z, _, _) = frames(c, ("What you see", "What the particles do", "What you write"), 6.65)
    for base, lines, foot in ((4.1, ((7, 1.0), (5, 0.7), (2.6, 0.85)), "before"), (0.95, ((5, 0.78), (2.6, 0.85)), "one line kept silent")):
        s = Sheet(c, (a + 0.3, b - 0.3, base, base + 1.9), 8, 1, "proton", (), "", PROTON, mark=False)
        for v, h in lines:
            s.bar(v, h, width=2.2)
        words(c, x, base - 0.4, foot)
    cross(c, s.x(7), s.y(0.3), 0.2)
    c.segment((s.x(5) - 0.4, s.y(0.7)), (s.x(5) + 0.4, s.y(0.7)), color=GREY, width=0.7, dash="dashed")
    words(c, s.x(5) + 0.1, s.y(0.78) + 0.3, "it grows", colour=PROTON)
    c.fixed = 1.0
    p, q, h, k = (y - 1.35, 2.3), (y + 1.35, 2.3), (y - 0.72, 3.65), (y + 0.72, 3.65)
    for u, v in ((p, h), (q, k)):
        c.segment(u, v, color="ink", width=2.6)
    for u in (p, q):
        elements.atom(c, u, "C", 0.45)
    for u in (h, k):
        elements.atom(c, u, "H", 0.33)
    between(c, h, k, colour=NOE, bend=0.75, short=0.36, width=2.0)
    words(c, y, 5.05, "through space")
    words(c, y, 1.1, "no bond joins the two")
    words(c, y, 0.6, "hydrogen atoms")
    c.text((z, 4.85), r"$\mathrm{rate} \propto \dfrac{1}{r^6}$")
    words(c, z, 3.05, "2 times as far:")
    c.text((z, 2.45), "$2^6 = 64$")
    words(c, z, 1.85, "times weaker")
