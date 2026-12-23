"""E1, Chapter 13, fig:cla-lab-line. The worked label of the lab: an invented shampoo with 14 names, their jobs and the line at 1 percent."""

from _e1 import page
from _e1_13 import FRONT, WARN, note
from _e1_label import pack

from chb.figlib import FULL, figure

NAMES = (("Aqua", "dissolves the rest"), ("Sodium Laureth Sulfate", "washes"), ("Cocamidopropyl Betaine", "washes"), ("Sodium Chloride", "makes it thick"),
         ("Glycerin", "holds water"), ("Parfum", "smells"), ("Phenoxyethanol", "keeps it"), ("Panthenol", "holds water"), ("Citric Acid", "sets how sour it is"),
         ("Hydrolyzed Silk", ""), ("Polyquaternium-10", ""), ("Linalool", "a part of the scent"), ("Limonene", "a part of the scent"), ("CI 42090", "colours it blue"))
assert len(NAMES) == 14 and sum(bool(j) for _, j in NAMES) == 12


@figure("e1-13-lab-line-at-one-percent", size=(FULL, 3.45), kind="drawing",
        alt="The back of an invented shampoo with 14 names, one in each line, and a job beside twelve of them. A dashed red line is drawn over Phenoxyethanol, the "
            "seventh name. A note says: the clue, at most 1 percent of this one. The names under the line are at most 1 percent too, and six stand over it.")
def label(c):
    page(c, FULL, 3.45)
    ends = pack(c, 0.4, 0.7, 5.2, 7.75, "Rain, shampoo, 250 g", [f"{k + 1}  {n}" for k, (n, _) in enumerate(NAMES)], FRONT, marks=(6,))
    for (_, (x, y)), (_, job) in zip(ends, NAMES):
        if job:
            c.segment((x + 0.1, y), (x + 0.6, y), color="mutedtext", width=0.6)
        note(c, x + 0.7, y, job or "?", colour="ink" if job else "mutedtext")
    y = (ends[5][0][1] + ends[6][0][1]) / 2
    c.segment((0.2, y), (12.9, y), color=WARN, width=1.3, dash="dashed")
    note(c, 9.6, y + 1.0, ["at most six names", r"are over 1\,\%"], colour=WARN)
    note(c, 9.6, y - 0.42, ["the clue: the law allows", r"at most 1\,\% of name 7,", "so all after it is", r"at most 1\,\% too"], colour=WARN)
