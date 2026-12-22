"""F2, Chapter 3, fig:eha-one-task. The greasy flask: the measure of each step, and what it leaves for the next one."""

from _f2_03 import GOOD, LIQUID, STEEL

from chb.figlib import FULL, figure, tint

ROWS = [("leave it out", "water, soap and a brush", "wet hands"),
        ("another, or less", "ethanol; three small rinses", "a little vapour that burns"),
        ("close it in", "in the hood, sash down", "two hands inside"),
        ("make a rule", "no flame in the room", "a day when one forgets"),
        ("wear something", "goggles, nitrile gloves", "a glove that holds one minute")]


@figure("f2-03-one-task-five-measures", size=(FULL, 2.2), kind="drawing",
        alt="A table with five rows. Leave it out: water, soap and a brush; left are wet hands. Another, or less: ethanol, three small rinses; left is a little vapour that burns. "
            "Close it in: in the hood, sash down; left are two hands inside. Make a rule: no flame in the room; left is a day when one forgets. "
            "Wear something: goggles, nitrile gloves; left is a glove that holds one minute.")
def table(c):
    c.view(0, 13.4, 0, 5.56)
    h = 0.92
    for x, words in ((0.2, "step"), (4.05, "measure"), (8.75, "what is left")):
        c.text((x, 5.12), words, pos="right", gap=0, color="muted")
    for i, (step, measure, left) in enumerate(ROWS):
        y = 4.75 - h * i
        c.polygon([(0.05, y - h + 0.08), (3.65, y - h + 0.08), (3.65, y), (0.05, y)], fill=tint(GOOD, 0.34 + 0.13 * i), color=None)
        c.text((0.2, y - h / 2 + 0.04), step, pos="right", gap=0)
        c.text((4.05, y - h / 2 + 0.04), measure, pos="right", gap=0)
        c.text((8.75, y - h / 2 + 0.04), left, pos="right", gap=0, color=LIQUID if i else "ink")
        if i < 4:
            c.segment((3.85, y - h + 0.04), (13.3, y - h + 0.04), color=tint(STEEL, 0.5), width=0.5)
