"""I2, Chapter 6, fig:spn-push-and-pull. A field that is not even, and what it does to two kinds of matter."""

from _i2_06 import page, pole, say
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK


@figure("i2-06-push-and-pull", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Field lines leave a magnet, close together at the pole and wide apart further out. A grain with single electrons is pulled to the place where the lines are close. A grain whose electrons are all paired is pushed to the "
            "place where they are wide apart, and its arrow is far shorter.")
def push_and_pull(c):
    page(c, FULL, 2.35)
    pole(c, 0.4, 1.9, 2.0, 3.95, "N", "#BE123C")
    for k in range(7):
        a = (k - 3) / 3
        pts = [(1.9 + 7.0 * t, 2.98 + a * (0.8 + 1.2 * t ** 1.35)) for t in [j / 24 for j in range(25)]]
        c.path(pts, color="muted", width=0.8, layer=BACK)
    for x, y, hue, words, tip, sub, col in ((4.6, 3.75, "#A7D7B5", "single electrons", -1.35, "paramagnetic: pulled in", "#15803D"), (4.6, 1.95, "#F2D46B", "only pairs", 0.5, "diamagnetic: pushed out", "#B45309")):
        c.arrow((x, y), (x + tip - (0.25 if tip < 0 else -0.35), y), color=col, width=2.6)
        c.circle((x, y), 0.27, fill=hue, color="ink", width=1.1)
        say(c, 9.2, y + 0.25, words, pos="right")
        say(c, 9.2, y - 0.25, sub, pos="right", hue=col)
    say(c, 2.6, 0.35, "lines close: strong field", hue="muted")
    say(c, 7.6, 0.35, "lines far apart: weak field", hue="muted")
