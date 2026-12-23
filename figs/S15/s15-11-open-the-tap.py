"""S15, Chapter 11, fig:bur-open-the-tap. The run of ex:bur-hydrochloric at four moments. One dot stands for 0.125 mmol."""

from _s15 import page, table
from _s15_11 import BASE, CLEAR, HPLUS, STRONG, flask, half, tip

from chb.figlib import FULL, figure

COLOURS = "real"
EACH = 0.125                                            # mmol for one dot
MOMENTS = [(0.0, CLEAR, 14, 0), (8.75, CLEAR, 7, 0), (17.5, CLEAR, 0, 0), (20.0, STRONG, 0, 2)]
for _v, _, _h, _o in MOMENTS:
    assert abs(HPLUS - _v * BASE - EACH * (_h - _o)) < 1e-9


def spots(c, x, y, n, sign):
    """n dots with a sign in the flask: rows of 5, 4, 3, 2 from the bottom up."""
    left, z = n, 0.24
    for most in (5, 4, 3, 2):
        row = min(most, left)
        for i in range(row):
            p = (x + (i - (row - 1) / 2) * 0.36, y + z)
            c.circle(p, 0.15, n=24, width=0.7, fill="white" if sign == "+" else "ink")
            c.segment((p[0] - 0.08, p[1]), (p[0] + 0.08, p[1]), width=0.9, color="ink" if sign == "+" else "white")
            if sign == "+":
                c.segment((p[0], p[1] - 0.08), (p[0], p[1] + 0.08), width=0.9)
        left, z = left - row, z + 0.36


@figure("s15-11-open-the-tap", size=(FULL, 2.9), kind="drawing",
        alt="Four times the same flask under the tip of a burette. After 0 mL there are fourteen dots with a plus sign, after 8.75 mL seven of them, after 17.5 mL none. In these three flasks the liquid has no colour. After 20.0 mL there are two dark dots with a minus sign, and the liquid is pink. "
            "A table below gives H+ left: 1.75, 0.875, 0 and 0 mmol, and OH- left over: 0, 0, 0 and 0.25 mmol.")
def f(c):
    page(c, FULL, 2.9)
    xs = [4.25 + 2.55 * k for k in range(4)]
    for x, (v, colour, h, o) in zip(xs, MOMENTS, strict=True):
        tip(c, x, 5.62)
        level = 1.55 + 0.012 * v
        assert half(level) > 0.34
        flask(c, x, 2.95, 1.0, level, colour)
        spots(c, x, 2.95, h or o, "+" if h else "-")
    rows = [["from the tube, mL", *[("0" if not v else f"{v:.3g}" if v < 10 else f"{v:.1f}") for v, *_ in MOMENTS]],
            [r"$\mathrm{H^+}$", *[("0" if not h else f"{h * EACH:g}") for _, _, h, _ in MOMENTS]],
            [r"$\mathrm{OH^-}$", *[("0" if not o else f"{o * EACH:g}") for _, _, _, o in MOMENTS]]]
    rows[1][0], rows[2][0] = "H$^+$ left, mmol", "OH$^-$ over, mmol"
    table(c, 0.05, 2.45, [2.93, 2.55, 2.55, 2.55, 2.55], rows, high=0.72)
