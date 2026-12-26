"""O2, Chapter 13, fig:sug-odd. How far β lies below α: 3.6 kJ/mol by the crowd, 1.36 kJ/mol by the dial, and the help of 2.2 kJ/mol between them."""

from _o2_13 import ALPHA, BETA, CENTRE, minus, page, say

from chb.figlib import FULL, figure

H = 2.4


@figure("o2-13-the-odd-preference", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two pairs of steps on a scale of energy. In both β is at zero. At the left, by the crowd, α lies 3.6 higher. At the right, by the dial, α lies only 1.36 higher. A green arrow of 2.2 points down between the two α steps: something helps α.")
def odd(c):
    page(c, FULL, H)
    up = lambda e: 1.35 + 1.05 * e
    for t in range(5):
        c.segment((1.2, up(t)), (13.0, up(t)), color="light", width=0.5)
        c.text((1.05, up(t)), minus(t), pos="left", gap=0)
    say(c, 0.3, 5.95, "kJ/mol", pos="right")
    for x, gap, words in ((3.5, 3.6, "what the crowd says"), (10.7, 1.36, "what the dial says")):
        c.segment((x - 1.3, up(0)), (x + 1.3, up(0)), color=BETA, width=2.4)
        c.segment((x - 1.3, up(gap)), (x + 1.3, up(gap)), color=ALPHA, width=2.4)
        say(c, x + 1.0, up(0) + 0.27, "β", BETA)
        say(c, x + 1.0, up(gap) + 0.27, "α", ALPHA)
        c.path([(x, up(0) + 0.06), (x, up(gap) - 0.06)], color="ink", width=0.9, arrow="<->")
        say(c, x - 0.15, up(gap / 2), f"{gap}", pos="left")
        say(c, x, 0.6, words)
    c.segment((4.8, up(3.6)), (7.3, up(3.6)), color=ALPHA, width=0.9, dash="dotted")
    c.segment((6.9, up(1.36)), (9.4, up(1.36)), color=ALPHA, width=0.9, dash="dotted")
    c.path([(7.1, up(3.6)), (7.1, up(1.36))], color=CENTRE, width=2.2, arrow="->")
    say(c, 7.35, up(2.6), "help for α: 2.2", CENTRE, "right")
