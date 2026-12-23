"""A1, Chapter 3, fig:std-two-answers. What two indicators find in 25 mmol of base that took up carbon dioxide."""

from _a1_03 import BASE, INDICATOR, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

START = 25.0


def first(gas):
    """The protons that the base takes to pH 8.3: the hydroxide that is left, and one for each carbonate."""
    return START - 2 * gas + gas


def second(gas):
    """The protons to pH 4: the hydroxide that is left, and two for each carbonate."""
    return START - 2 * gas + 2 * gas


assert [first(g) for g in (0.5, 1, 2)] == [24.5, 24.0, 23.0] and second(2) == START


@figure("a1-03-one-base-two-answers", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="The found base in mmol against the carbon dioxide that came in, from 0 to 2 mmol. With the indicator near pH 4 a flat line at 25 mmol. With the one at pH 8.3 a line that "
            "falls from 25 to 24.5 at 0.5 mmol, 24 at 1 mmol and 23 at 2 mmol.")
def answers(c):
    page(c, FULL, 2.1)
    f = ph.Frame(c, (0, 2), (22.5, 25.5), box=(1.2, 1.05, 9.3, 4.8))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(23, 24, 25), grid=True)
    c.curve(f.pts([0, 2], [second(0), second(2)]), color=BASE, width=2.2)
    c.curve(f.pts([0, 2], [first(0), first(2)]), color=INDICATOR, width=2.2, dash="dashed")
    for g in (0.5, 1, 1.5, 2):
        c.circle(f(g, first(g)), 0.09, n=24, fill=INDICATOR, color=INDICATOR)
        c.circle(f(g, second(g)), 0.09, n=24, fill=BASE, color=BASE)
    c.text(f(2, 25) + (0.35, 0), STRUT + "indicator near pH 4", pos="right", color=BASE)
    c.text(f(2, 23) + (0.35, 0), STRUT + "indicator at pH 8.3", pos="right", color=INDICATOR)
    c.text((1.35, 5.1), STRUT + "base that the acid finds, mmol", pos="right", color="mutedtext")
    c.text((9.3, 0.28), STRUT + "carbon dioxide that came in, mmol", pos="left", color="mutedtext")
