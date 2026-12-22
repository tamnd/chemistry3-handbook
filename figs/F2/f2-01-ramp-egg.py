"""F2, Chapter 1, fig:rsk-ramp-egg. The sheet for two eggs, filled in."""

from _f2_01 import sheet, sheet_high

from chb.figlib import FULL, figure

HEAD = [(0.15, "task", "boil two eggs"), (5.4, "date", "4 May"), (7.7, "who", "Mai"), (10.1, "near", "Nam, 4 years")]
ROWS = [("R", ["1 litre of boiling water and its steam, 100 °C", "a hot pan with a long handle, a hot plate"]),
        ("A", ["The pan tips on the way to the sink: sometimes, a bad burn.", "Nam pulls at the handle: rare, very bad, and for him."]),
        ("M", ["The handle points to the wall.", "Nam sits at the table.", "The pan stays on the stove until it is cold.", "The eggs come out with a spoon, into cold water."]),
        ("P", ["A burn goes under cool running water for 20 minutes.", "The tap is free, and my father is in the next room."]),
        ("W", ["water: sink, when it is cold; shells: bin"]), ("S", ["The bell rings, or Nam gets up: plate off first."])]
HIGH = sheet_high(HEAD, ROWS)


@figure("f2-01-ramp-egg", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="The sheet filled in by hand. Task: boil two eggs. Date: 4 May. Who: Mai. Near: Nam, 4 years. Hazards: 1 litre of boiling water and its steam, 100 °C; a hot pan with a "
            "long handle and a hot plate. Risk: the pan tips on the way to the sink, sometimes, a bad burn; Nam pulls at the handle, rare, very bad, and for him. "
            "Minimize: the handle points to the wall; Nam sits at the table; the pan stays on the stove until it is cold; the eggs come out with a spoon, into cold water. "
            "Prepare: a burn goes under cool running water for 20 minutes; the tap is free, and my father is in the next room. Where: water into the sink when it is "
            "cold, shells into the bin. Stop: the bell rings, or Nam gets up; plate off first.")
def ramp_egg(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    sheet(c, 0.1, 13.3, HIGH + 0.05, HEAD, ROWS)
