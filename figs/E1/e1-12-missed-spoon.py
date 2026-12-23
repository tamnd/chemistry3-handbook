"""E1, Chapter 12, fig:pil-missed. The bucket with no spoon in the sixth hour, and two ways to go on."""

from _e1 import page
from _e1_12 import ACTIVE, saw, teeth, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

END = 12
ALL = list(range(END))
USUAL = ([t for t in ALL if t != 6], [1] * (END - 1))
TWICE = (USUAL[0], [2 if t == 7 else 1 for t in USUAL[0]])


@figure("e1-12-missed-spoon", size=(FULL, 2.35), kind="graph",
        alt="Two graphs of spoons in the bucket against hours, with the line at 2 and the level with no mistake in grey. The spoon at hour 6 is missing, and the level falls to one half. Left: one "
            "spoon comes at hour 7, and the level comes back below the line. Right: two spoons come at hour 7, and the level jumps to 2.5, above the line.")
def missed(c):
    page(c, FULL, 2.35)
    for k, ((times, sizes), t) in enumerate(((USUAL, "one spoon as usual"), (TWICE, "two spoons at once"))):
        x = 0.75 + 6.6 * k
        f = ph.Frame(c, (0, END), (0, 3), box=(x, 0.95, x + 5.8, 4.85))
        f.axes("", "", "", "", xticks=range(0, 13, 2), yticks=(0, 1, 2, 3), over=(0.12, 0.12))
        teeth(c, f, saw(ALL, [1] * END, END), color="muted", width=0.8)
        pts = saw(times, sizes, END)
        teeth(c, f, pts, color=ACTIVE, width=1.4)
        c.path([f(0, 2), f(END, 2)], color="ink", width=0.8, dash="dashed")
        low, top = min(p[1] for p in pts if 6 < p[0] <= 7), max(p[1] for p in pts)
        assert abs(low - 0.5) < 0.01 and (abs(top - 2.5) < 0.01 if k else top < 2)
        c.arrow(f(6, 0.05), f(6, 0.82), color="ink", width=0.9)
        c.text(f(6, 0.36), "no spoon", pos="left", halo=True, gap=4)
        words(c, x + 2.9, 5.3, t)
        if k:
            c.text(f(7.15, 2.62), "over the line", pos="right", halo=True, gap=2)
        c.text((x + 5.9, 0.25), "hours", pos="left", gap=0)
    c.text((0.05, 5.75), "spoons in the bucket", pos="right", gap=0, color="mutedtext")
