"""F6, Chapter 4, fig:phg-lab-sheet. The sheet of the data lab: eight rows with an empty frame for the full gain; row A is filled in."""

from _f6_04 import CREAM, FULL, GREY, SOURCE, TODAY, W, WOOD, box, figure, gain, page, say, tint


TIN, LEAD, ZINC = (gain("Sn", 1, 2),), (gain("Pb", 1, 1), gain("Pb", 3, 4)), (gain("Zn", 1, 1),)
LIME = (100 * 18.015 / 56.077, 100 * 44.009 / 56.077)           # with water, and with fixed air
ROWS = (("A", "Brun", "tin", TIN, 100 * 7 / 38), ("B", "Cardan", "lead", LEAD, 0), ("C", "Cesalpino", "lead", LEAD, 0), ("D", "Boyle", "tin", TIN, 0),
        ("E", "Boyle", "zinc", ZINC, 0), ("F", "Boyle", "zinc", ZINC, 0), ("G", "Boyle", "quicklime", LIME, 0), ("H", "Lavoisier", "tin", TIN, 0))
assert [round(v, 1) for v in (*TIN, *LEAD, *ZINC, *LIME)] == [27.0, 7.7, 10.3, 24.5, 32.1, 78.5] and round(100 * ROWS[0][4] / TIN[0]) == 68


@figure("f6-04-lab-old-gains", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A sheet with eight rows, A to H, and a scale from 0 to 80 percent. Each row has a frame that is as long as the full "
            "gain: tin 27.0, lead 7.7 with a second mark at 10.3, zinc 24.5, quicklime 32.1 with a second mark at 78.5. In row A a "
            "filled bar goes to 18.4 percent, and 68 is written beside it. The other frames are empty.")
def lab_old_gains(c):
    page(c, FULL, 3.3)
    box(c, 0.05, 0.05, W - 0.05, 8.35, CREAM, WOOD, 0.9)
    at = lambda v: 4.0 + v * 0.0975
    for v in range(0, 81, 20):
        c.segment((at(v), 0.95), (at(v), 7.75), color=tint(WOOD, 0.7), width=0.6)
        say(c, at(v), 0.65, str(v), color=GREY)
    say(c, 3.4, 0.65, "gain, percent", pos="left", color=GREY)
    say(c, W - 0.25, 8.05, "percent of the full gain", pos="left", color=GREY)
    for k, (name, who, what, fulls, found) in enumerate(ROWS):
        y = 7.3 - 0.83 * k
        say(c, 0.25, y, rf"\textbf{{{name}}}", pos="right", color=SOURCE, size="normalsize")
        say(c, 0.75, y, f"{who}, {what}", pos="right")
        if found:
            box(c, at(0), y - 0.24, at(found), y + 0.24, SOURCE, None)
            say(c, W - 0.6, y, f"{100 * found / fulls[0]:.0f}", pos="left", color=SOURCE)
        else:
            c.segment((W - 1.55, y - 0.2), (W - 0.6, y - 0.2), color=WOOD, width=0.7, dash="dotted")
        c.polygon([(at(0), y - 0.24), (at(fulls[0]), y - 0.24), (at(fulls[0]), y + 0.24), (at(0), y + 0.24)], color=TODAY, fill=None, width=1.3)
        for more in fulls[1:]:
            c.path([(at(fulls[0]), y - 0.24), (at(more), y - 0.24), (at(more), y + 0.24), (at(fulls[0]), y + 0.24)], color=TODAY, width=1.0, dash="dashed")
