"""B3, Chapter 4, fig:rpl-paper-gates. The 100 cards of the lab, 72 with a cross and 28 with a hook, and the two gates that let a cross pass only with a 1."""

from _b3 import EDGE, RIGHT, cross, hook, page
from _b3_01 import words
from chb.figlib import FULL, figure


def die(c, x, y, s=0.8):
    c.rounded_rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, 0.14, fill="white", color=EDGE, width=1.4)
    c.circle((x, y), 0.09, fill="#BE123C", color=None)


@figure("b3-04-paper-gates", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="On the left ten rows of ten small cards, 72 with a red cross and 28 with a hook. In the middle two gates, each with a die that shows a one. An arrow leads through both gates to a pile, and an arrow down from each gate leads to the place for cards that are out.")
def paper_gates(c):
    page(c, FULL, 2.75)
    hooks = set(sorted(range(100), key=lambda k: (37 * k + 11 * (k // 10)) % 101)[:28])
    if len(hooks) != 28:
        raise ValueError("there are not 28 hooks")
    for k in range(100):
        x, y = 0.5 + 0.47 * (k % 10), 6.05 - 0.55 * (k // 10)
        c.rounded_rect(x - 0.2, y - 0.235, x + 0.2, y + 0.235, 0.04, fill="white", color="#94A3B8", width=0.7)
        if k in hooks:
            hook(c, x, y, 0.12, width=1.3)
        else:
            cross(c, x, y, 0.09, width=1.2)
    words(c, 2.6, 0.45, "72 crosses and 28 hooks")
    for k in range(2):
        x = 7.1 + 2.6 * k
        c.arrow((x - 1.75 if k == 0 else x - 1.6, 4.2), (x - 0.4, 4.2), color="ink", width=1.4)
        c.path([(x - 0.25, 2.9), (x - 0.25, 5.4), (x + 0.25, 5.4), (x + 0.25, 2.9)], color=RIGHT, width=2.4)
        die(c, x, 6.0)
        words(c, x + 0.55, 6.0, f"gate {k + 1}", "right")
        c.arrow((x, 2.75), (x, 1.75), color="#BE123C", width=1.2)
        words(c, x, 1.45, "2 to 6: out", colour="#BE123C")
    c.arrow((10.1, 4.2), (11.3, 4.2), color="ink", width=1.4)
    for k in range(4):
        c.rounded_rect(11.6 + 0.08 * k, 3.6 + 0.08 * k, 12.6 + 0.08 * k, 4.7 + 0.08 * k, 0.06, fill="white", color="#94A3B8", width=0.8)
    words(c, 12.2, 3.2, "passed")
    words(c, 12.2, 2.75, "with a 1")
    words(c, 8.4, 0.45, "a hook needs no roll in the first round")
