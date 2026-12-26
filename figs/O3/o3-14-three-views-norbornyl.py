"""O3, Chapter 14: three views norbornyl."""

from _o3_14 import places
from _o3_14_draw import FULL, page, cage, GREY, np, sign, words, figure


@figure("o3-14-three-views-norbornyl", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a narrow tube with a frozen sample in a stream of cold gas. (b) What the "
            "particles do: a cage of seven carbon atoms with one plus sign beside it. (c) What the symbols say: a spectrum "
            "with one line for two carbon atoms.")
def three_views_norbornyl(c):
    page(c, FULL, 2.35)
    for k, t in enumerate(("(a) what you see", "(b) what the particles do", "(c) what the symbols say")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.75, 0.06, color=GREY, width=0.7)
        words(c, x + 2.1, 0.35, t)
    c.rounded_rect(1.95, 1.9, 2.55, 3.6, 0.2, fill="#DCEAF7", color=None, layer=1)
    c.path([(1.9, 5.3), (1.9, 2.1), (2.0, 1.85), (2.25, 1.72), (2.5, 1.85), (2.6, 2.1), (2.6, 5.3)], color=GREY, width=1.3)
    for x in (0.75, 1.25, 3.25, 3.75):
        c.arrow((x, 1.75), (x, 3.0), color="#1D4ED8", width=0.9)
    words(c, 2.25, 1.2, "cold gas around a tube", "mutedtext")
    q = cage(c, places("norbornane"), (6.7, 3.35), 0.95, names=" " * 7)
    sign(c, 8.25, 4.95, 0.22)
    words(c, 6.7, 1.2, "seven carbon atoms", "mutedtext")
    c.segment((9.3, 2.0), (13.0, 2.0), color="ink", width=0.8)
    f = np.linspace(-1, 1, 200)
    c.path([(11.15 + 1.7 * t, 2.0 + 2.5 / (1 + (t / 0.05) ** 2)) for t in f], color="ink", width=1.3)
    words(c, 11.15, 4.85, "C1 and C2")
    words(c, 11.15, 1.2, "one line for two atoms", "mutedtext")
