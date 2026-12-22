"""F2, Chapter 11, fig:air-lab-states-two. The states E to H of a small line, for lab:air-follow-the-gas. The answers are in the table of the lab and not in the picture."""

from _f2_11_line import state

from chb.figlib import FULL, figure

STATES = [("E", {"stopper": False}), ("F", {"supply": False}), ("G", {"turned": "off", "stopper": False}), ("H", {"blocked": True})]


@figure("f2-11-lab-states-two", size=(FULL, 2.55), kind="drawing",
        alt="Four small lines side by side, each with a gas tube, a bubbler, a vacuum tube, two taps and a flask with two necks. E: the left tap is open, the tap over the flask leads to the gas tube, and the second neck has no stopper. F: the left tap is closed, the tap over the flask leads to the gas tube, and the stopper is in. G: the left tap is open, the tap over the flask is closed, and there is no stopper. H: as in A, but a dark plug closes the way out of the bubbler.")
def states(c):
    c.view(0, 13.4, 0, 6.45)
    for i, (letter, how) in enumerate(STATES):
        state(c, 0.1 + 3.38 * i, letter, **how)
