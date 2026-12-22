"""P2, Chapter 5, fig:far-piston-question. The brown gas under a piston before the push, and an empty cylinder with a question."""

from _p2_05 import K_SPLIT, alpha, shade

from chb.figlib import BACK, WIDE, figure

W, H = 3.0, 5.0                                        # the room for the gas before the push
A = alpha(K_SPLIT, 1)
P = 2 * A / (1 + A)                                    # NO2 at 25 °C and 1 bar
assert f"{P:.3f}" == "0.318"


@figure("p2-05-piston-question", size=(WIDE, 2.3), kind="drawing",
        alt="Two glass cylinders with a piston. In the left one the piston is high and the room below it is full of light brown "
            "gas. In the right one the piston has gone down to half the height, and the room below it has no colour but a "
            "question mark.")
def piston_question(c):
    c.view(-1.2, 11.2, -1.0, 7.1)
    for x, h, fill, words in ((0, H, shade(P), "at rest, 1 bar"), (7, H / 2, "#FFFFFF", "after a second")):
        c.path([(x, 0), (x + W, 0), (x + W, h), (x, h)], closed=True, color=None, fill=fill, layer=BACK)
        c.path([(x, 5.9), (x, 0), (x + W, 0), (x + W, 5.9)], width=1.2)
        c.path([(x + 0.05, h), (x + W - 0.05, h), (x + W - 0.05, h + 0.4), (x + 0.05, h + 0.4)], closed=True, width=0.8, fill="#D6DBE1")
        c.segment((x + W / 2, h + 0.4), (x + W / 2, 6.5), width=2.2)
        c.text((x + W / 2, 0), words, pos="below", gap=6)
    c.text((7 + W / 2, H / 4), "?", pos="center", gap=0)
    c.arrow((3.9, 2.6), (6.1, 2.6), width=1.4)
    c.text((5.0, 2.6), "half the room", pos="above", gap=5)
