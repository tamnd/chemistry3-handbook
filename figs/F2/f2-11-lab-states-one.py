"""F2, Chapter 11, fig:air-lab-states-one. The states A to D of a small line, for lab:air-follow-the-gas. The answers are in the table of the lab and not in the picture."""

from _f2_11_line import state

from chb.figlib import FULL, figure

STATES = [("A", {}), ("B", {"turned": "off"}), ("C", {"turned": "vacuum"}), ("D", {"turned": "vacuum", "stopper": False})]


@figure("f2-11-lab-states-one", size=(FULL, 2.55), kind="drawing",
        alt="Four small lines side by side, each with a gas tube, a bubbler, a vacuum tube, two taps and a flask with two necks. A: the left tap is open, the tap over the flask leads to the gas tube, and the stopper is in. B: the left tap is open, the tap over the flask is closed, and the stopper is in. C: the tap over the flask leads to the vacuum tube, and the stopper is in. D: the same as C, but the second neck of the flask has no stopper.")
def states(c):
    c.view(0, 13.4, 0, 6.45)
    for i, (letter, how) in enumerate(STATES):
        state(c, 0.1 + 3.38 * i, letter, **how)
