"""B3, Chapter 9, fig:rbs-step. One round of the ribosome in five frames. The moving figure is interactive/one-step-in-five-frames."""

from _b3 import EDGE, GREY, WRONG, page
from _b3_01 import lines, panel, words
from _b3_09 import ONE, STEP, THREE, TWO, small
from chb.figlib import FULL, figure

OLD = GREY
FRAMES = [
    ("1  come", "it stands on its word"),
    ("2  test", "three pairs? if not, it falls off"),
    ("3  join", "the chain goes over"),
    ("4  shift", "three letters further"),
    ("5  leave", "place A is open again"),
]


@figure("b3-09-one-step-in-five-frames", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Five small ribosomes and a legend. One: a loaded transfer RNA comes into place A while the chain hangs in place P. Two: its three letters are tested. Three: the chain has gone over to the transfer RNA in place A. Four: both have moved one place to the left, together with the message. Five: the empty one leaves from place E, and place A is open.")
def five(c):
    page(c, FULL, 3.6)
    s, w, h = 0.66, 4.42, 4.5
    for k in range(6):
        x0, y0 = 0.1 + w * (k % 3), 4.62 - h * (k // 3)
        x, y = x0 + (2.0 if k < 3 else 2.22), y0 + 0.88
        if k < 5:
            panel(c, x0, y0, x0 + 4.24, y0 + 4.4, GREY, 0.985)
            words(c, x0 + 0.15, y0 + 4.12, FRAMES[k][0], "right")
        old, new = [ONE, OLD, OLD], [TWO, ONE, OLD, OLD]
        row = [OLD, ONE, TWO, THREE]
        if k == 0:
            small(c, x, y, s, {"P": ONE, "A": (TWO, 0.75, None)}, row, chains=[("P", old), ("A", [TWO])])
            c.arrow((x0 + 3.95, y + 2.75), (x0 + 3.35, y + 2.75), color=TWO, width=1.3)
        elif k == 1:
            small(c, x, y, s, {"P": ONE, "A": TWO}, row, chains=[("P", old), ("A", [TWO])])
            u = x + 3 * STEP * s
            c.rounded_rect(u - 0.5, y - 0.22, u + 0.5, y + 0.6, 0.1, color=WRONG, width=1.5)
        elif k == 2:
            e = small(c, x, y, s, {"P": ONE, "A": TWO}, row, chains=[("A", new)])
            c.arrow((e["P"][0] - 0.35, e["P"][1] + 0.5), (e["A"][0] - 0.2, e["A"][1] + 0.5), color="ink", width=1.2)
        elif k == 3:
            small(c, x, y, s, {"E": ONE, "P": TWO}, row[1:], first=-1, chains=[("P", new)])
            c.arrow((x + 1.95, y), (x + 1.36, y), color="ink", width=1.3)
        elif k == 4:
            small(c, x, y, s, {"E": (ONE, -0.62, None), "P": TWO}, row[1:], first=-1, chains=[("P", new)])
            c.arrow((x - 1.35, y + 2.2), (x - 1.95, y + 2.6), color=ONE, width=1.3)
        else:
            for i, (name, t) in enumerate((("E", "exit"), ("P", "the chain hangs here"), ("A", "the next one comes here"))):
                words(c, x0 + 0.35, y0 + 3.55 - 0.42 * i, name)
                words(c, x0 + 0.65, y0 + 3.55 - 0.42 * i, t, "right")
            for i, (ink, t) in enumerate(((ONE, "holds the chain at first"), (TWO, "comes with a new bead"), (THREE, "the word that is next"))):
                c.rounded_rect(x0 + 0.18, y0 + 1.96 - 0.42 * i, x0 + 0.5, y0 + 2.18 - 0.42 * i, 0.04, fill=ink, color=None)
                words(c, x0 + 0.65, y0 + 2.07 - 0.42 * i, t, "right")
            lines(c, x0 + 0.18, y0 + 0.65, ("then it begins again, with",  "the next word"), "right", EDGE)
        if k < 5:
            for name, d in (("E", -1), ("P", 0), ("A", 1)):
                words(c, x + 3 * STEP * s * d, y - 0.45, name, colour="mutedtext")
