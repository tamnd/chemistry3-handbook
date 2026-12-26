"""I2, Chapter 6, fig:spn-answer-cobalt. The measured moment of the cobalt salt beside the two foretold ones."""

from _i2_06 import GREY, HUE, MOMENTS, TWIN, mark, page, say, spin_only
from chb.figlib import FULL, figure


@figure("i2-06-answer-unknown-cobalt", size=(FULL, 1.05), aspect="auto", kind="graph",
        alt="A ruler of moments from 0 to 6. One single electron gives 1.73, three give 3.87, and the measured value is 4.88.")
def answer_unknown_cobalt(c):
    page(c, FULL, 1.05)
    x = lambda v: 1.0 + 1.9 * v
    c.segment((x(0), 0.95), (x(6), 0.95), width=1.2)
    for v in range(7):
        c.segment((x(v), 0.95), (x(v), 0.8), width=1.0)
        say(c, x(v), 0.45, str(v), small=True)
    for n, words in ((1, "Q, one single: 1.73"), (3, "P, three single: 3.87")):
        c.segment((x(spin_only(n)), 0.95), (x(spin_only(n)), 1.65), color=GREY, width=2.2)
        say(c, x(spin_only(n)), 1.95, words, hue="muted")
    mark(c, (x(MOMENTS[TWIN["Co"]][-1]), 1.0), "Co", 0.17)
    say(c, x(4.88) + 0.35, 1.45, "measured: 4.88", pos="right", bold=True, hue=HUE["Co"])
