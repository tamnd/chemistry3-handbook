"""B2, Chapter 4, fig:nad-missing-rung. A piece of the ladder with X between two neighbours."""

from _b2_04 import ELECTRON, LABEL, page, say
from chb.figlib import FULL, figure

H = 2.3


@figure("b2-04-problem-missing-rung", size=(FULL, H), kind="graph",
        alt="Three rungs, the most negative one at the top. The top rung is NAD plus and NADH at minus 0.32 volt, the bottom one is pyruvate and "
            "lactate at minus 0.19 volt. Between them is a dashed rung with X and XH2 and a question mark. An arrow points up from it with K prime "
            "0.0020, and another one points down with K prime 60.")
def draw(c):
    page(c, FULL, H)
    ya, yb, yx = 4.9, 0.95, 2.6
    for y, a, b, e in ((ya, r"$\mathrm{NAD^+}$", "NADH", "$-$0.32 V"), (yb, "pyruvate", "lactate", "$-$0.19 V")):
        c.segment((4.3, y), (8.3, y), color=ELECTRON, width=2.4)
        say(c, 4.1, y, a, "left")
        say(c, 8.5, y, b, "right")
        say(c, 1.9, y, e, "left", "mutedtext")
    c.segment((4.3, yx), (8.3, yx), color=LABEL, width=2.0, dash="dashed")
    say(c, 4.1, yx, "X", "left", LABEL)
    say(c, 8.5, yx, r"$\mathrm{XH_2}$", "right", LABEL)
    say(c, 1.9, yx, "? V", "left", LABEL)
    c.arrow((6.9, yx + 0.12), (6.9, ya - 0.12), width=1.1)
    c.arrow((6.9, yx - 0.12), (6.9, yb + 0.12), width=1.1)
    say(c, 7.1, (ya + yx) / 2, r"$K' = 2.0 \times 10^{-3}$", "right")
    say(c, 7.1, (yb + yx) / 2, r"$K' = 60$", "right")
