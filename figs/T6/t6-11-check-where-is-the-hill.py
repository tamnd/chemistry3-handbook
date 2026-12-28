"""T6, Chapter 11, section 4. Check: the same tube with twice the flow."""

# names
from _t6 import REAL, TUBE, page, plot, says, words
from _t6_11 import hill

from chb.figlib import FULL, figure
# end

H = 2.7


@figure("t6-11-check-where-is-the-hill", size=(FULL, H), kind="graph",
        alt="The temperature along a tube in percent of its length. A solid line shows a hill of 23 kelvin with its top at 34 percent. Three dashed lines are offered for the doubled flow: a has its top at 17 percent, b at 34 percent, c at 69 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 10.2, 5.7), (0, 100), (340, 375), (0, 25, 50, 75, 100), (340, 350, 360, 370), "place in the tube in percent of its length", "temperature in K", grid=True)
    rows = hill(345, end=200.0, n=4000)
    c.path([at(s, t) for s, t, _ in rows if s <= 100][::8], color=TUBE, width=2.4)
    for f, name, y in ((0.5, "a", 1.0), (1.0, "b", 0.86), (2.0, "c", 1.0)):
        pts = [at(s * f, 345 + (t - 345) * y) for s, t, _ in rows if s * f <= 100]
        c.path(pts[::8], color=REAL, width=1.6, dash="dashed")
        s = 34.4 * f
        x, yy = at(s, 345 + 22.8 * y)
        words(c, x, yy + (0.25 if name != "b" else -0.3), name)
    words(c, 11.9, 3.9, ["Solid: the old flow.", "Dashed: three", "answers for twice", "the flow."])
    says(c, 13.35, 0.4, "computed and drawn")
