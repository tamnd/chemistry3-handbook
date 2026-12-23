"""P3, Chapter 4, fig:one-share-of-work. The largest share against the temperature of the hot bath."""

from _p3_04 import HEAT, WORK, ZERO, page, ph, say

from chb.figlib import WIDE, figure

H = 2.7


def share(hot, cold=20.0):
    return 1 - (cold + ZERO) / (hot + ZERO)


OLD, NEW = share(100), share(550, 30)
assert round(OLD, 3) == 0.214 and round(NEW, 3) == 0.632 and NEW < share(550) < NEW + 0.013


@figure("p3-04-share-of-work", size=(WIDE, H), kind="graph",
        alt="The largest share of heat that becomes work against the temperature of the hot bath from 20 to 1000 degrees Celsius, with a cold bath of 20 degrees. The curve "
            "starts at zero, reaches 21 percent at 100 degrees and 64 percent at 550 degrees, and gets flat below 80 percent.")
def share_of_work(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 1050), (0, 105), box=(1.0, 0.85, 9.3, 5.9))
    f.axes("t_\\mathrm{h}", "\\eta_\\mathrm{max}", "°C", "\\%", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0, 20, 40, 60, 80, 100), over=0.25, grid=False)
    c.segment(f(0, 100), f(1050, 100), color=HEAT, width=0.9, dash="dashed")
    say(c, *f(520, 100), "never reached", HEAT, "below", gap=2)
    f.curve(lambda t: 100 * share(t), 20, 1040, color=WORK)
    for t, s, words, pos in ((100, OLD, "old steam engine: 21.4 \\%", "right"), (550, NEW, "modern station: 63.2 \\%", "below right")):
        c.circle(f(t, 100 * s), 0.1, color=None, fill="ink")
        say(c, *f(t, 100 * s), words, pos=pos, gap=5)
