"""F3, Chapter 5, fig:bud-lab-decision. What to do with the gap between a result and the table."""

from _f3_05 import LATER, MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

STEPS = ((r"less than 1 $u$", READ, ("No sign of a", "missing line.")), (r"1 to 3 $u$", LATER, ("It happens. Repeat", "with ten coins.")),
         (r"more than 3 $u$", MEAN, ("A line is missing", "or far too small.")))


@figure("f3-05-lab-decision", size=(FULL, 1.8), kind="drawing",
        alt="A box with the question: how large is the gap between my result and the table, in units of my u? Three arrows lead to three boxes. "
            "Less than 1 u: no sign of a missing line. 1 to 3 u: it happens, repeat with ten coins. More than 3 u: a line is missing or far too "
            "small.")
def lab_decision(c):
    c.rounded_rect(-6.6, 5.0, 6.6, 7.0, 0.3, color=SPREAD, width=1.0, fill=tint(SPREAD, 0.88))
    c.text((0, 6.0), r"the gap to the table, counted in $u$")
    for x, (head, colour, words) in zip((-9.5, 0, 9.5), STEPS, strict=True):
        c.arrow((x * 0.55, 5.0), (x, 3.75), width=0.9)
        c.rounded_rect(x - 4.3, 0, x + 4.3, 3.7, 0.3, color=colour, width=1.0, fill=tint(colour, 0.88))
        c.text((x, 2.95), head, color=colour)
        c.text((x, 1.8), words[0])
        c.text((x, 0.85), words[1])
