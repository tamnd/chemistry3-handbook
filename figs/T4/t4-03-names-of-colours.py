"""T4, Chapter 3, Section 6. Names of trade: what each colour counts, and what one has to ask."""

from _t4_03 import FULL, figure, page, rect, says, tint, words

H = 3.1
ROWS = (("grey", "#6B7280", ["from gas or coal"], ["the smoke goes", "into the air{}"], ["How much CO₂", "for one tonne?"]),
        ("blue", "#1864AB", ["the same plant"], ["a part of the CO₂", "is caught"], ["Which part, and what", "leaks before the plant?"]),
        ("green", "#2B8A3E", ["water and", "electricity"], ["no carbon", "in the equation"], ["Which power plant", "ran for it?"]),
        ("turquoise", "#0C8599", ["methane,", "split by heat"], ["the carbon", "stays solid"], ["Who takes", "the carbon?"]))


@figure("t4-03-names-of-colours", size=(FULL, H), kind="drawing",
        alt="A table of names. Grey hydrogen comes from gas or coal, and the smoke goes into the air: ask how much for one tonne. Blue comes from the same plant, and a part of the carbon dioxide is caught: ask which part, and what leaks before. Green comes from water and electricity: ask which power plant ran for it. Turquoise comes from methane that heat splits, and the carbon stays solid: ask who takes it.")
def way(c):
    page(c, FULL, H)
    for x, t in ((0.2, "name"), (2.1, "source"), (5.3, "what the name says"), (9.1, "what to ask")):
        words(c, x, 7.4, t, pos="right", colour="mutedtext")
    c.segment((0.2, 7.05), (13.3, 7.05), width=0.8)
    for k, (name, colour, source, tells, ask) in enumerate(ROWS):
        y = 6.25 - 1.45 * k
        rect(c, 0.2, y - 0.3, 1.9, y + 0.3, colour=colour, fill=tint(colour, 0.75))
        words(c, 1.05, y, name)
        words(c, 2.1, y, source, pos="right")
        words(c, 5.3, y, tells, pos="right")
        words(c, 9.1, y, ask, pos="right")
    says(c, 13.3, 0.35, "our reading of names of trade, not of a law")
