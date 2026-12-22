"""F2, Chapter 3, fig:eha-what-the-sheet. Two invented lines of a data sheet: one names nothing, and one names material, thickness, time and what to do."""

from _f2_03 import GOOD, LIQUID, STEEL

from chb.figlib import WIDE, figure, tint


@figure("f2-03-what-the-sheet-said", size=(WIDE, 2.0), kind="drawing",
        alt="Two cards with the heading Hand protection. The first says only: Wear suitable gloves. Beside it stands: suitable for what? The second says: Laminate film, 0.06 mm. "
            "Breakthrough: over 480 min. Splash: change at once. Beside it stands: material, thickness, time, after a drop.")
def sheet(c):
    c.view(0, 10.7, 0, 5.0)
    for y0, y1, lines, notes, colour in ((3.35, 4.85, ("Wear suitable gloves.",), ("which ones,", "for how long?"), LIQUID),
                                         (0.15, 3.0, ("Laminate film, 0.06 mm.", "Breakthrough: over 480 min.", "After a drop: change at once."),
                                          ("material, thickness", "time", "what to do"), GOOD)):
        c.rounded_rect(0.1, y0, 6.6, y1, 0.08, fill="white", color=STEEL, width=0.9)
        c.polygon([(0.13, y1 - 0.62), (6.57, y1 - 0.62), (6.57, y1 - 0.04), (0.13, y1 - 0.04)], fill=tint(STEEL, 0.8), color=None)
        c.text((0.35, y1 - 0.34), "Hand protection", pos="right", gap=0)
        for i, words in enumerate(lines):
            c.text((0.35, y1 - 0.98 - 0.66 * i), words, pos="right", gap=0)
        for i, words in enumerate(notes):
            y = y1 - 0.98 - 0.66 * i if len(notes) == 3 else y1 - 0.5 - 0.55 * i
            c.text((7.35, y), words, pos="right", gap=0, color=colour)
            if len(notes) == 3:
                c.segment((6.7, y), (7.25, y), color=colour, width=0.7)
