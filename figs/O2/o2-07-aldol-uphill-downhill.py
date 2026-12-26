"""O2, Chapter 7, fig:ald-up-down. The aldol of ethanal lies lower than its partners, the aldol of acetone higher."""

from _o2_07 import FULL, RIGHT, WRONG, figure, page, say, smooth

H = 2.5
ONE = 0.095                                               # the centimetres for 1 kJ/mol


@figure("o2-07-aldol-uphill-downhill", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two pictures with one axis of energy. Left, two molecules of ethanal and, behind a dashed pass, their aldol at a lower level: 15 kJ/mol down. Right, two molecules of acetone and, behind a dashed pass, their aldol at a higher level: 10 kJ/mol up.")
def two(c):
    page(c, FULL, H)
    zero = 2.45
    c.path([(0.35, 0.5), (0.35, 6.0)], color="ink", width=0.9, arrow="->")
    say(c, 0.55, 6.0, "energy", "mutedtext", "right")
    for x, name, change, colour, words in ((0.65, "2 ethanal", -14.85, RIGHT, "15 kJ/mol down"), (7.45, "2 acetone", 10.1, WRONG, "10 kJ/mol up")):
        end = zero + ONE * change
        c.segment((x, zero), (x + 1.7, zero), color="ink", width=2.2)
        c.segment((x + 4.2, end), (x + 5.9, end), color="ink", width=2.2)
        c.path(smooth([(x + 1.7, zero), (x + 2.95, 4.9), (x + 4.2, end)]), color="muted", width=1.1, dash="dashed")
        c.segment((x + 1.7, zero), (x + 5.9, zero), color="light", width=0.8, dash="dashed")
        c.path([(x + 5.05, zero), (x + 5.05, end + (0.06 if change < 0 else -0.06))], color=colour, width=1.6, arrow="->")
        say(c, x + 0.85, zero + 0.35, name)
        say(c, x + 5.05, end + (0.35 if change > 0 else -0.35), "the aldol")
        say(c, x + 5.05, zero + (0.35 if change < 0 else -0.35), words, colour)
        say(c, x + 2.95, 5.2, "the pass", "mutedtext")
    c.segment((7.12, 0.5), (7.12, 5.7), color="light", width=0.8)
