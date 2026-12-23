"""E1, Chapter 12, fig:pil-old. Where old medicines go."""

from _e1 import page
from _e1_ideas import box

from chb.figlib import FULL, figure

G, R = "#0F6868", "#BE123C"


@figure("e1-12-old-tablets-go-where", size=(FULL, 2.0), kind="drawing",
        alt="From a box, old or not needed, a thick arrow goes to: a place that takes medicines back, often the pharmacy. A second arrow goes to: no such place near you, ask the pharmacy or the town "
            "for the rule of your country. Two broken arrows go to: an open bin, where a child finds it, and: a drain, which ends in a river.")
def old(c):
    page(c, FULL, 2.0)
    box(c, 1.6, 2.55, 2.7, 1.1, ["old, or no", "longer needed"])
    b = box(c, 8.95, 4.4, 8.6, 0.95, ["first: a place that takes medicines back,", "often the pharmacy"], G, strong=True)
    d = box(c, 8.95, 3.15, 8.6, 0.95, ["no such place near you: ask the pharmacy or", "the town what the rule of your country is"], G)
    e = box(c, 8.95, 1.95, 8.6, 0.75, "an open bin: a child or an animal finds it", R)
    g = box(c, 8.95, 0.85, 8.6, 0.75, "the sink: it ends in a river", R)
    for k, q in enumerate((b, d, e, g)):
        t = (4.6, q[1])
        c.path([(2.98, 2.55 + 0.12 * (1.5 - k)), (3.6, 2.55 + 0.12 * (1.5 - k)), (4.05, t[1]), (4.3, t[1])], color=G if k < 2 else R, width=1.5 if k == 0 else 0.9, dash="solid" if k < 2 else "dashed")
        c.arrow((4.28, t[1]), (4.6, t[1]), color=G if k < 2 else R, width=1.5 if k == 0 else 0.9)
