"""F2, Chapter 1, fig:rsk-ramp-hole. Check question: a sheet in which one field says "be careful" and the last line is empty."""

from _f2_01 import sheet, sheet_high

from chb.figlib import FULL, figure

HEAD = [(0.15, "task", "carry tea into the garden"), (5.4, "date", "6 June"), (7.7, "who", "Minh"), (9.9, "near", "four guests")]
ROWS = [("R", ["1 litre of hot tea, a pot of glass"]), ("A", ["I trip over the step at the door: sometimes, a bad burn."]), ("M", ["Be careful."]),
        ("P", ["A burn goes under cool running water for 20 minutes.", "The garden tap works."]), ("W", ["The leaves go to the compost."]), ("S", [""])]
HIGH = sheet_high(HEAD, ROWS, short=True)


@figure("f2-01-ramp-with-a-hole", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="A sheet for a pot of tea. Task: carry tea into the garden. Date: 6 June. Who: Minh. Near: four guests. Hazards: 1 litre of hot tea; a pot of glass. Risk: "
            "I trip over the step at the door, sometimes, a bad burn. Minimize: be careful. Prepare: a burn goes under cool running water for 20 minutes; the garden tap "
            "works. Where: the leaves go to the compost. The line on what would make me stop is empty.")
def ramp_hole(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    sheet(c, 0.1, 13.3, HIGH + 0.05, HEAD, ROWS, label=2.62, short=True)
