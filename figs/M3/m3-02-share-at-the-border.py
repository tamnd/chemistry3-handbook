"""M3, Chapter 2, Section 2.3. The share of the atoms at borders against the width of the grains."""

# names
from _m3 import CRACK, METAL, curve, mark, page, powers, says, words

from chb.figlib import FULL, figure
# end

H = 2.85


@figure("m3-02-share-at-the-border", size=(FULL, H), kind="graph",
        alt="Two lines on axes with powers of ten. The share of the atoms at borders falls from nearly all at 1 nm to a few thousandths of a percent at 100 micrometres. The exact line and the short form lie on each other above 10 nm and part below it. Three squares mark 10 nm, 1 micrometre and 50 micrometres.")
def draw(c):
    page(c, FULL, H)
    D = 0.6                                                  # nm, the width of a border
    at = powers(c, (1.9, 1.4, 12.6, 6.1), (1, 1e5), (1e-3, 100), [(0, "1 nm"), (1, "10 nm"), (2, "0.1 µm"), (3, "1 µm"), (4, "10 µm"), (5, "0.1 mm")],
                [(-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")], "width $d$ of a grain", r"share of the atoms at borders, in percent")
    def exact(e):
        return 100 * (1 - (1 - D / 10**e) ** 3)
    def short(e):
        return 100 * 3 * D / 10**e
    def put(e, y):
        return at(10**e, y)
    curve(c, put, exact, 0.0, 5.0, METAL, 2.2)
    curve(c, put, short, 0.2553, 5.0, CRACK, 1.4, dash="dashed")
    for d, name, dx, dy in ((10, r"18\,\%", 0.65, 0.25), (1000, r"0.18\,\%", 0.75, 0.25), (50000, r"0.0036\,\%", 0.0, 0.6)):
        p = at(d, 300 * D / d)
        mark(c, *p)
        words(c, p[0] + dx, p[1] + dy, name)
    words(c, 2.55, 4.55, ["exact"], colour=METAL, pos="right")
    c.segment((2.95, 4.78), put(0.2, exact(0.2)), color=METAL, width=0.7)
    words(c, 4.4, 5.85, r"short form $3\delta/d$", colour=CRACK, pos="right")
    c.segment((4.4, 5.85), put(0.45, short(0.45)), color=CRACK, width=0.7)
    says(c, 13.35, 0.2, r"computed for cubes with a border of 0.6 nm")
