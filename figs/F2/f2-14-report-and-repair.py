"""F2, Chapter 14, fig:emg-report. A full report of the bottle that broke, with its five fields."""

from _f2_14 import BAD, GOOD, SPILL, STEEL, WATER, words

from chb.figlib import FULL, figure

FIELDS = [
    (STEEL, ["What happened"], ["Tuesday, 3 p.m., room 12. A full bottle of acetone fell from the edge", "of the bench by the window and broke. Nobody was hurt."]),
    (BAD, ["What could have", "happened"], ["Two metres further on a hot plate was switched on.", "With the window shut, the vapour could have caught fire."]),
    (SPILL, ["Why it had", "looked normal"], ["Bottles stand at the edge every day, because the shelf is full of empty", "boxes. The same bottle was caught a week ago, and nobody told it."]),
    (GOOD, ["What is repaired"], ["The boxes go to the cellar by Friday. The shelf is for bottles only.", "On Monday somebody looks."]),
    (WATER, ["Who is told"], ["The group on Wednesday, the rooms next door, the safety office."]),
]


@figure("f2-14-report-and-repair", size=(FULL, 2.7), kind="drawing",
        alt="A page with five fields. What happened: a full bottle of acetone fell from the edge of the bench and broke, nobody was hurt. What could have happened: a hot plate two metres away was switched on. Why it had looked normal: bottles stand at the edge every day, because the shelf is full of empty boxes. What is repaired: the boxes go to the cellar by Friday, and on Monday somebody looks. Who is told: the group, the rooms next door, the safety office.")
def report(c):
    c.view(0, 13.4, 0, 6.83)
    x0, x1, top, h = 0.15, 13.25, 6.7, 1.18
    y = top - 0.62
    c.polygon([(x0, y - 5 * h), (x1, y - 5 * h), (x1, top), (x0, top)], fill="white", width=1.2)
    words(c, x0 + 0.25, top - 0.31, r"\textbf{Report}", pos="right")
    words(c, x1 - 0.25, top - 0.31, "no name is needed", pos="left", color="mutedtext")
    for i, (colour, head, lines) in enumerate(FIELDS):
        a = y - i * h
        c.polygon([(x0, a - h), (x0 + 0.55, a - h), (x0 + 0.55, a), (x0, a)], fill=colour, color=None)
        c.text((x0 + 0.275, a - h / 2), r"\textbf{" + str(i + 1) + "}", color="white", gap=0)
        words(c, x0 + 0.72, a - h / 2 + 0.2 * (len(head) - 1), head, color=colour, pos="right", step=0.4)
        words(c, x0 + 3.45, a - h / 2 + 0.2 * (len(lines) - 1), [r"\textit{" + s + "}" for s in lines], pos="right", step=0.4)
        c.segment((x0, a), (x1, a), width=0.7)
    c.polygon([(x0, y - 5 * h), (x1, y - 5 * h), (x1, top), (x0, top)], width=1.2)
