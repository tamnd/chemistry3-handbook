"""M3, Chapter 4, section 4. The factor at the end of a slit against the radius of its end."""

# names
import math

from _m3 import CRACK, LINE, mark, page, powers, says, words

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("m3-04-sharp-end-high-stress", size=(FULL, H), aspect="auto", kind="graph",
        alt="A straight falling line on axes with powers of ten: the factor of the stress at the end of a slit 20 millimetres long, against the radius of its end. At 10 millimetres, a round hole, the factor is 3. At 0.5 millimetres it is 9.9, at 0.05 millimetres 29. At the radius of 0.25 nanometres, the distance of two atoms, it is 12,650.")
def sharp(c):
    page(c, FULL, H)
    names = (("0.1\\,nm", -7), ("1\\,nm", -6), ("10\\,nm", -5), ("0.1\\,µm", -4), ("1\\,µm", -3), ("10\\,µm", -2), ("0.1\\,mm", -1), ("1\\,mm", 0), ("10\\,mm", 1))
    at = powers(c, (1.8, 1.5, 12.8, 7.0), (1e-7, 20), (1, 1e5), [(p, w) for w, p in names], ((0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"), (5, "100,000")),
                "radius at the end of the slit", "factor of the stress", minor=False)

    def f(r):
        return 1 + 2 * math.sqrt(10 / r)

    c.path([at(10 ** (-7 + 8 * i / 100), f(10 ** (-7 + 8 * i / 100))) for i in range(101)], color=CRACK, width=2.2)
    for r, t, pos in ((10, "3, a round hole", "below left"), (0.5, "9.9", "above right"), (0.05, "29, the slit of the example", "above right"), (2.5e-7, "12,650, as sharp as an atom", "right")):
        x, y = at(r, f(r))
        mark(c, x, y, colour=CRACK, r=0.1)
        words(c, x + (0.12 if "left" not in pos else -0.05), y + (0.24 if "above" in pos or pos == "right" else -0.28), t, pos="left" if "left" in pos else "right")
    # the slit
    x, y = 4.0, 2.45
    c.rounded_rect(x - 1.2, y - 0.09, x + 1.2, y + 0.09, 0.09, color=LINE, width=1.2, fill="#ffffff")
    c.path([(x - 1.2, y - 0.3), (x + 1.2, y - 0.3)], arrow="<->", width=0.9)
    words(c, x, y - 0.55, "20 mm")
    says(c, 13.35, 0.22, "computed")
