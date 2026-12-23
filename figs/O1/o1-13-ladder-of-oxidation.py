"""O1, Chapter 13, fig:oxy-ladder. A primary, a secondary and a tertiary alcohol and how far each can climb."""

from math import cos, radians, sin

from _o1_13 import OUT, WRONG, mark, page, star, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.6
RED = "#C8102E"
C3 = (180, "H_3C", 1, "ink", -0.13)
OH = (0, "OH", 1, RED, 0.13)
UP, DOWN = 90, 270
COLUMNS = (("primary", (("ethanol", (C3, (UP, "H", 1, OUT), (DOWN, "H", 1, OUT), OH), (UP, DOWN)),
                        ("ethanal", (C3, (50, "O", 2, RED), (-50, "H", 1, OUT)), (-50,)),
                        ("ethanoic acid", (C3, (50, "O", 2, RED), (-50, "OH", 1, RED, 0.13)), ()))),
           ("secondary", (("propan-2-ol", (C3, (UP, "H", 1, OUT), (DOWN, "CH_3", 1, "ink", 0.13), OH), (UP,)),
                          ("propanone", (C3, (50, "O", 2, RED), (-50, "CH_3", 1, "ink", 0.13)), ()))),
           ("tertiary", (("2-methylpropan-2-ol", (C3, (UP, "CH_3", 1, "ink", 0.13), (DOWN, "CH_3", 1, "ink", 0.13), OH), ()),)))
for _, rungs in COLUMNS:
    assert [len(m) for *_, m in rungs] == list(range(len(rungs) - 1, -1, -1))        # one hydrogen atom less on each rung


@figure("o1-13-ladder-of-oxidation", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three ladders side by side. The primary alcohol ethanol has two marked hydrogen atoms and climbs over ethanal to ethanoic acid. The secondary alcohol propan-2-ol has one "
            "marked hydrogen atom and climbs to propanone. The tertiary alcohol 2-methylpropan-2-ol has none and stays on the lowest rung.")
def ladder(c):
    page(c, FULL, H)
    high = (1.75, 4.55, 7.2)
    for k, (kind, rungs) in enumerate(COLUMNS):
        x = 2.25 + 4.5 * k
        top = high[len(rungs) - 1]
        for s in (-1.85, 1.85):
            c.segment((x + s, 0.2), (x + s, top + 0.95 if len(rungs) > 1 else 3.1), color="light", width=2.4, layer=FILL)
        for j, (name, parts, marks) in enumerate(rungs):
            y = high[j]
            for deg, *_ in [p for p in parts if p[0] in marks]:
                mark(c, (x + 0.8 * cos(radians(deg)), y + 0.8 * sin(radians(deg))), OUT, 0.22, 0.78)
            star(c, (x, y), parts, bond=0.8)
            words(c, x, y - 1.33 if j == 0 else y - 1.1, name)
            if j:
                a = high[j - 1] + (1.08 if j == 1 else 0.85)
                c.path([(x, a), (x, y - 1.38)], color="accent", width=1.1, arrow="->")
                words(c, x + 0.15, (a + y - 1.38) / 2, "2 e$^-$", "accent", "right")
        if len(rungs) == 1:
            words(c, x, 3.45, "no step", WRONG)
        words(c, x, 8.75, kind, "accent")
