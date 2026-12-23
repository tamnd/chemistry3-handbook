"""A2, Chapter 6, fig:cnm-needle. A nucleus with spin 1/2 with and against a weak and a strong field, on two levels of energy. The
gap is drawn in proportion to the field, which is three times stronger on the right. A picture, without numbers."""

from _a2 import CARBON, GREY, page, tint
from _a2_06 import words

from chb.figlib import FULL, figure

H = 2.45
GAP = 0.5                                     # half of the gap in centimetres for one unit of the field


@figure("a2-06-needle-in-a-field", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pictures side by side. In a weak field the two levels of energy lie close together, in a field three times stronger they lie three times as far apart. On the lower level the arrow of the "
            "nucleus points with the field, on the upper level against it. The distance is marked Delta E.")
def needle(c):
    page(c, FULL, H)
    mid = 3.2
    for x, b, name, n in ((1.6, 1, "a weak field", 2), (7.9, 3, "a field three times stronger", 6)):
        words(c, x + 2.5, 0.35, name)
        for k in range(n):                    # the field as arrows, more of them for the stronger one
            u = x + 0.15 * k - 0.075 * (n - 1)
            c.arrow((u, 1.0), (u, 5.4), color=GREY, width=0.7)
        words(c, x, 5.75, "$B$", "mutedtext")
        for up, sign in ((True, 1), (False, -1)):
            y = mid + sign * GAP * b
            c.segment((x + 1.0, y), (x + 3.6, y), color="ink", width=1.4)
            z = x + 1.45 if up else x + 2.05
            c.circle((z, y), 0.24, color=CARBON, fill=tint(CARBON, 0.75), width=1.0)
            d = -0.42 if up else 0.42
            c.arrow((z, y - d), (z, y + d), color=CARBON, width=1.6)
        c.arrow((x + 2.95, mid - GAP * b), (x + 2.95, mid + GAP * b), color="ink", width=0.9, both=True)
        words(c, x + 3.05, mid, r"$\Delta E$", pos="right")
        words(c, x + 3.7, mid + GAP * b + (0.12 if b == 1 else 0), "against", pos="right")
        words(c, x + 3.7, mid - GAP * b - (0.12 if b == 1 else 0), "with", pos="right")
    c.arrow((0.55, 1.0), (0.55, 5.4), color="ink", width=0.8)
    words(c, 0.6, 5.75, "energy")
