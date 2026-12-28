"""T6, Chapter 12, summary. Small, thin, fast."""

from _t6 import A, LINE, page, panel, says, tint, words
from _t6_12 import REACT, SKIN, bubble, crowd, film_curve, liquid

from chb.figlib import FILL, FULL, figure

H = 2.75


@figure("t6-12-summary-small-thin-fast", size=(FULL, H), kind="drawing",
        alt="Three cards. Small: one large bubble becomes many small ones, and the surface a grows. Thin: a thick film becomes a thin one, and the transfer coefficient grows. Fast: a sagging curve starts steeper at the skin, and the enhancement factor grows.")
def way(c):
    page(c, FULL, H)
    for i, (name, what, how) in enumerate((("small", r"$a$ grows", "a finer stone"), ("thin", r"$k_\mathrm{m}$ grows", "stirring"), ("fast", r"$f_\mathrm{en}$ grows", "a partner"))):
        x0 = 0.15 + 4.5 * i
        panel(c, x0, 0.65, x0 + 4.2, 6.85, name)
        words(c, x0 + 2.1, 1.55, what)
        words(c, x0 + 2.1, 1.0, how, colour="mutedtext")
        c.arrow((x0 + 1.95, 4.0), (x0 + 2.35, 4.0), color=LINE, width=1.6)
    bubble(c, 1.15, 4.0, 0.8)
    for x, y, r in crowd([0.17] * 16, 2.6, 2.4, 4.3, 5.6, seed=3):
        bubble(c, x, y, r, width=0.8)
    for x, w in ((4.95, 0.95), (7.3, 0.3)):
        liquid(c, x, 2.4, x + 1.35, 5.6, share=0.8)
        c.path([(x, 2.4), (x + w, 2.4), (x + w, 5.6), (x, 5.6)], closed=True, color=None, width=0, fill=tint(A, 0.8), layer=FILL)
        c.segment((x, 2.4), (x, 5.6), color=SKIN, width=2.2)
        c.path([(x, 5.2), (x + w, 2.4), (x + 1.35, 2.4)], color=A, width=2.0)
    for x, ha in ((9.45, 0.01), (11.75, 6)):
        liquid(c, x + 1.1, 2.4, x + 1.4, 5.6, share=0.8)
        c.segment((x, 2.4), (x, 5.6), color=SKIN, width=2.2)
        c.segment((x, 2.4), (x + 1.4, 2.4), color=LINE, width=0.8)
        c.path([(x + 1.1 * j / 60, 2.4 + 2.8 * film_curve(j / 60, ha)) for j in range(61)] + [(x + 1.4, 2.4)], color=REACT if ha > 1 else A, width=2.0)
    says(c, 13.35, 0.3, "drawn, not to scale")
