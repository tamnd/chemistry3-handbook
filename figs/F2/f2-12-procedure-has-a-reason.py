"""F2, Chapter 12, fig:nbk-reason. A procedure with the reason and the sign of trouble beside each step."""

from _f2_12 import ASK, OK, said, title

from chb.figlib import FULL, figure, tint

ROWS = [("Take the clips out while all is dry.", "Wet sand sticks to steel.", "sand on the clips"),
        ("Add 50 mL of water at 40 °C, stir.", "Salt dissolves, sand does not.", "grains with corners"),
        ("Wait 5 minutes.", "The sand sinks.", "still cloudy"),
        ("Pour the water first, the sand last.", "Fine sand closes the paper.", "drops get slow"),
        ("Rinse twice with 15 mL of water.", "Salt water stays in the sand.", "a white crust"),
        ("Dry in open air, weigh twice.", "Water has a mass too.", "the mass still falls")]
HIGH = 0.75 + 0.62 * len(ROWS)


@figure("f2-12-procedure-has-a-reason", size=(FULL, HIGH / 2.54), kind="graph",
        alt="A table with six steps, the reason of each and a sign that it goes wrong. " + " ".join(f"{i + 1}. {a} Why: {b} Sign: {s}." for i, (a, b, s) in enumerate(ROWS)))
def reason(c):
    c.view(0, 13.46, 0, HIGH)
    top = HIGH - 0.65
    c.polygon([(5.75, 0.05), (10.2, 0.05), (10.2, top), (5.75, top)], fill=tint(OK, 0.9), color=None)
    c.polygon([(10.3, 0.05), (13.4, 0.05), (13.4, top), (10.3, top)], fill=tint(ASK, 0.9), color=None)
    title(c, 0.1, HIGH - 0.32, "step", pos="right")
    title(c, 5.9, HIGH - 0.32, "why", color=OK, pos="right")
    title(c, 10.45, HIGH - 0.32, "watch for", color=ASK, pos="right")
    for i, (a, b, s) in enumerate(ROWS):
        y = top - 0.31 - 0.62 * i
        said(c, 0.1, y, f"{i + 1}.  {a}")
        said(c, 5.9, y, b)
        said(c, 10.45, y, s)
        c.segment((0.05, y + 0.31), (13.4, y + 0.31), color="light", width=0.6)
