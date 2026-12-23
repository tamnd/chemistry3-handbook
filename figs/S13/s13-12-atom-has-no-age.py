"""S13, Chapter 12, fig:dec-atom-has-no-age. A new atom and an old atom have the same chance for the next half-life."""

from _s13 import page
from _s13_12 import GONE, LIVE, atom

from chb.figlib import FULL, figure


@figure("s13-12-atom-has-no-age", size=(FULL, 2.0), kind="drawing",
        alt="Two lines of time. On the upper one an atom was made a minute ago. On the lower one an atom was made two hours ago. "
            "Both are whole at the line that says now. To the right of it both have the same bar for the next 22 minutes: one half "
            "says that it decays, and one half says that it is still there.")
def two(c):
    page(c, FULL, 2.0)
    now, k = 7.3, 5.2 / 120
    c.segment((now, 0.55), (now, 4.35), color="ink", width=0.8, dash="dashed")
    c.text((now, 4.65), "now")
    c.text((10.7, 4.65), "the next 22 minutes")
    for y, age, words in ((3.4, 1, "made 1 minute ago"), (1.4, 120, "made 2 hours ago")):
        x = now - k * age
        c.segment((x, y), (now - 0.3, y), color="ink", width=1.0)
        c.segment((x, y - 0.15), (x, y + 0.15), color="ink", width=1.2)
        c.text((x - 0.15 if age < 60 else x + 1.5, y if age < 60 else y + 0.35), words, pos="left" if age < 60 else "center")
        atom(c, now, y, 0.3)
        for i, (colour, w) in enumerate(((GONE, "decays"), (LIVE, "still there"))):
            u = 8.4 + 2.35 * i
            c.path([(u, y - 0.33), (u + 2.35, y - 0.33), (u + 2.35, y + 0.33), (u, y + 0.33)], closed=True, color="ink", width=0.8, fill="white" if i == 0 else "#CCFBF1")
            c.text((u + 1.175, y), w, size="footnotesize")
            c.label((u + 1.175, y - 0.62), "1/2", pos="center", size="footnotesize")
