"""O1, Chapter 8, fig:sub-five-people. How the five authors of 1935 shared the work, and the decay of their iodine."""

from _o1_08 import IN, OUT, TURNED, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HALF = 24.0                # minutes, the half-life given in the paper
LEFT = [100 * 0.5 ** k for k in range(4)]
assert LEFT[3] == 12.5


@figure("o1-08-five-people-1935", size=(FULL, 2.7), kind="drawing",
        alt="Left: two lanes. Juliusburger, Topley and Weiss count the new iodine: run, stop, separate, count. Hughes and Masterman watch the "
            "light: fill the tube, read the angle, wait, read it again. Right: a curve of the radioactivity that is left, 100 percent at the start, 50 at 24 "
            "minutes, 25 at 48 and 12.5 at 72.")
def five_people(c):
    page(c, FULL, 2.7)
    for y, who, what, steps, colour in (
            (5.55, "Juliusburger, Topley, Weiss", "count the new iodine", ("run", "stop", "separate", "count"), OUT),
            (2.35, "Hughes, Masterman", "watch the light", ("fill", "read", "wait", "read"), IN)):
        words(c, 0.2, y + 0.75, who, colour, "right")
        words(c, 0.2, y + 0.25, what, "mutedtext", "right")
        for k, t in enumerate(steps):
            x = 0.2 + 1.72 * k
            c.rounded_rect(x, y - 1.05, x + 1.45, y - 0.35, 0.1, fill=tint(colour, 0.88), color=colour, width=0.8)
            words(c, x + 0.725, y - 0.7, t)
            if k < 3:
                c.path([(x + 1.47, y - 0.7), (x + 1.7, y - 0.7)], color=colour, width=0.9, arrow="->")
    f = ph.Frame(c, (0, 80), (0, 100), box=(8.6, 1.05, 13.1, 5.6))
    f.axes(x="t", y="", xunit="min", yunit="", xticks=[0, 24, 48, 72], yticks=[0, 25, 50, 100])
    words(c, 8.1, 6.3, "radioactivity left, in percent", "ink", "right")
    f.curve(lambda t: 100 * 0.5 ** (t / HALF), 0, 80, color=TURNED)
    for k, v in enumerate(LEFT):
        f.point(HALF * k, v, color=TURNED)
