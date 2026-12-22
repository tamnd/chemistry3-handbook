"""P1, Chapter 5, fig:lin-problem-mixed-lamp. The strip of a lamp with two elements, each line with its place to 1 nm."""

from _p1_05 import CODES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
LINES = sorted(CODES["H"] + CODES["Hg"])
assert [round(w) for w, _ in LINES] == [405, 410, 434, 436, 486, 546, 577, 579, 656]


@figure("p1-05-problem-mixed-lamp", size=(FULL, 1.35), kind="spectrum", aspect="auto",
        alt="A dark strip with nine lines, at 405, 410, 434, 436, 486, 546, 577, 579 and 656 nanometres.")
def problem_mixed_lamp(c):
    s = Strip(c, 0.4, 13.0, 0.0, 0.9).ground().lines(LINES, width=1.3)
    side = {405: "left", 410: "right", 434: "left", 436: "right", 577: "left", 579: "right"}
    for w, _ in LINES:
        n = round(w)
        dx = {"left": -0.28, "right": 0.28}.get(side.get(n), 0) * (0.3 if n == 410 else 1)
        c.segment((s.x(w), 0.9), (s.x(w) + dx, 1.15), color="ink", width=0.5)
        c.text((s.x(w) + dx, 1.15), str(n), pos="above", gap=2, size="footnotesize")
    s.scale()
