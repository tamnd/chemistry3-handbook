"""Q2, Chapter 11, fig:chg-three-views. Water in a glass, as balls and sticks, and as a cloud."""

from _q2_11 import BACK, FLAT, FULL, GREY, MARK, SMALL, atoms, cloud, in_plane, look, np, page, rect, sticks, words

from chb.figlib import figure

COLOURS = "real"


@figure("q2-11-three-views-water", size=(FULL, 2.45), kind="three-views",
        alt="Three panels. Left a glass of water. Middle water as balls and sticks, oxygen above and two hydrogen atoms below. Right a map of closed lines that crowd round "
            "oxygen, bulge toward the two hydrogen atoms and join in one outer line.")
def fig(c):
    page(c, FULL, 2.45)
    words(c, 2.0, 5.85, "What you hold")
    words(c, 6.3, 5.85, "What we draw")
    words(c, 11.0, 5.85, "What was computed")
    c.path([(1.03, 4.1), (2.97, 4.1), (2.78, 1.35), (1.22, 1.35)], closed=True, color=None, fill="#D6EAF8", layer=BACK)
    c.path([(0.93, 5.1), (1.2, 1.2), (2.8, 1.2), (3.07, 5.1)], color=GREY, width=1.6)
    c.segment((1.03, 4.1), (2.97, 4.1), color="#5DADE2", width=1.2)
    words(c, 2.0, 0.55, "a glass of water", size=SMALL)
    sticks(c, "water", (6.3, 3.1), 1.75, look(0, 0, FLAT), np.array([0, 0, 0.3]), r=0.5, names=True, width=3.0)
    words(c, 6.3, 0.55, "borders chosen by hand", size=SMALL)
    f = cloud(c, (9.1, 1.4), 0.86)
    rect(c, 9.1, 1.4, 9.1 + 0.86 * 4.6, 1.4 + 0.86 * 4.5, color=GREY, width=0.6)
    for s, p in atoms("water"):
        q = f(*in_plane(p))
        c.circle(q, 0.045, color=None, fill="ink", layer=MARK)
        words(c, q[0] + (0 if s == "O" else 0.13 if q[0] > 11.1 else -0.13), q[1] + (0.3 if s == "O" else 0), s, pos="middle" if s == "O" else "right" if q[0] > 11.1 else "left", gap=0)
    words(c, 11.08, 0.8, "one line = half of the", size=SMALL)
    words(c, 11.08, 0.3, "density inside it", size=SMALL)
