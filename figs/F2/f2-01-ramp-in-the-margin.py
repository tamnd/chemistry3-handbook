"""F2, Chapter 1, fig:rsk-ramp-margin. Four lines of the sheet for two eggs, the questions of a second person, and what was changed after them."""

from _f2_01 import CALM, FIELDS, HOT, WATER, WAY, tint, words

from chb.figlib import FULL, figure

ROWS = [("R", "1 litre of boiling water", "half a litre, just over the eggs", "How much? All of it can spill."),
        ("M", "Nam sits at the table.", "He has his book, and I look first.", "For how long?"),
        ("M", "The eggs go into cold water.", "The bowl stands beside the stove.", "How far do you carry a hot egg?"),
        ("P", "The tap is free.", "No dishes in the sink: I looked.", "How do you know?")]


@figure("f2-01-ramp-in-the-margin", size=(FULL, 1.95), kind="drawing",
        alt="Four lines of the sheet with a question in the margin and a change in blue. One litre of boiling water: how much? All of it can spill. Change: half a litre, just "
            "over the eggs. Nam sits at the table: for how long? Change: he has his book, and I look first. The eggs go into cold water: how far do you carry a hot egg? "
            "Change: the bowl stands beside the stove. The tap is free: how do you know? Change: no dishes in the sink, I looked.")
def ramp_margin(c):
    c.view(0, 13.4, 0, 4.9)
    h, x1, top = 1.18, 7.6, 4.85
    c.polygon([(0.1, top - 4 * h), (x1, top - 4 * h), (x1, top), (0.1, top)], fill="white", width=1.1)
    for i, (k, line, new, ask) in enumerate(ROWS):
        y = top - h * (i + 0.5)
        colour = {"R": HOT, "M": CALM, "P": WATER}[k]
        assert FIELDS[k][0] == colour
        c.polygon([(0.1, y - h / 2), (0.62, y - h / 2), (0.62, y + h / 2), (0.1, y + h / 2)], fill=colour, color=None)
        c.text((0.36, y), r"\textbf{" + k + "}", color="white", gap=0)
        words(c, 0.85, y + 0.22, r"\textit{" + line + "}", pos="right")
        words(c, 0.85, y - 0.22, r"\textit{" + new + "}", pos="right", color=WAY)
        if i:
            c.segment((0.1, y + h / 2), (x1, y + h / 2), width=0.6)
        c.path([(8.35, y + 0.22), (x1 - 0.25, y + 0.22)], color=HOT, width=1.2, arrow="->")
        words(c, 8.5, y + 0.22, ask, pos="right", color=HOT)
    c.segment((8.0, top), (8.0, top - 4 * h), color=tint(HOT, 0.6), width=0.7)
