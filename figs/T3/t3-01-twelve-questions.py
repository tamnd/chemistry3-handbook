"""T3, Chapter 1, fig:www-twelve-questions. The wheel of the twelve questions with the chapters that answer them."""

import math

from _t3 import BACK, GREY, MASS, ROUND, page, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-twelve-questions", size=(FULL, 3.6), kind="drawing",
        alt="A wheel with twelve boxes round a hub that says ask one question earlier. 1, why is the waste made at all, Chapter 3. 2, "
            "how many of the atoms arrive, Chapter 3. 3, does the way need a poison, Chapter 2. 4, does the product harm somebody, "
            "Chapter 9. 5, what for all the solvent, Chapter 4. 6, why hot, why cold, Chapter 6. 7, where does the carbon come "
            "from, Chapter 7. 8, which steps are only a detour, Chapter 3. 9, is there a helper that comes back, Chapter 5. 10, "
            "where is it in thirty years, Chapter 8. 11, who notices, and how fast, volume T8. 12, what if all goes wrong, Chapter "
            "2 and volume T4.")
def views(c):
    page(c, FULL, 3.6)
    Q = [(["Why is the waste", "made at all?"], "Ch 3"), (["How many of the", "atoms arrive?"], "Ch 3"), (["Does the way", "need a poison?"], "Ch 2"), (["Does the product", "harm somebody?"], "Ch 9"),
         (["What is all the", "solvent for?"], "Ch 4"), (["Why hot?", "Why cold?"], "Ch 6"), (["Where does the", "carbon come from?"], "Ch 7"), (["Which steps are", "a detour?"], "Ch 3"),
         (["Is there a helper", "that comes back?"], "Ch 5"), (["Where is it in", "thirty years?"], "Ch 8"), (["Who notices,", "and how fast?"], "T8"), (["What if all", "goes wrong?"], "Ch 2, T4")]
    places = [(1.75 + 3.32 * i, 8.1) for i in range(4)] + [(11.71, 5.75), (11.71, 3.4)] + [(11.71 - 3.32 * i, 1.05) for i in range(4)] + [(1.75, 3.4), (1.75, 5.75)]
    hub = (6.73, 4.575)
    c.circle(hub, 1.45, color="ink", width=1.4, fill=tint(MASS, 0.85))
    words(c, *hub, ["ask one", "question", "earlier"])
    for i, ((q, where), (x, y)) in enumerate(zip(Q, places, strict=True)):
        d = math.hypot(x - hub[0], y - hub[1])
        u = ((x - hub[0]) / d, (y - hub[1]) / d)
        c.segment((hub[0] + 1.45 * u[0], hub[1] + 1.45 * u[1]), (x - 0.5 * u[0], y - 0.5 * u[1]), color=GREY, width=0.8, layer=BACK)
        other = "T" in where and "Ch" not in where
        c.rounded_rect(x - 1.59, y - 0.78, x + 1.59, y + 0.78, 0.14, color=GREY if other else MASS, width=1.0, fill=tint(GREY, 0.88) if other else "#FFFFFF", dash="dashed" if other else "solid")
        c.circle((x - 1.27, y + 0.45), 0.23, fill=tint(MASS, 0.75), color=MASS, width=0.7)
        words(c, x - 1.27, y + 0.45, str(i + 1), size="footnotesize")
        words(c, x + 0.18, y + 0.2, q, line=0.38, size="footnotesize")
        words(c, x + 1.5, y - 0.55, where, pos="left", colour=ROUND, size="footnotesize")
