"""P3, Chapter 4, fig:one-ts-area-is-heat. The heats and the work of the best round as areas."""

from _p3_04 import COLD, HEAT, QC, QH, ROUND, S_ROUND, TC, TH, WORK, area, page, ph, say

from chb.figlib import FULL, figure

H = 2.25
assert abs(TH * S_ROUND - QH) < 1e-9 and abs(TC * S_ROUND + QC) < 1e-9 and abs((TH - TC) * S_ROUND - ROUND) < 1e-9


@figure("p3-04-ts-area-is-heat", size=(FULL, H), kind="graph",
        alt="The plane of temperature and entropy. A column 5.76 joules per kelvin wide goes from zero up to 500 kelvin. The part below 300 kelvin is 1729 joules, the part above it "
            "1153 joules, and a brace at the side marks the whole column, 2882 joules.")
def areas(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 12), (0, 560), box=(1.1, 0.85, 11.6, 4.9))
    s0, s1 = 2.2, 2.2 + S_ROUND
    f.axes("S", "T", "J/K", "K", xticks=(s0, s1), xticklabels=("S_1", "S_1 + 5.76"), yticks=(0, 100, 200, 300, 400, 500), over=0.25, grid=False)
    area(c, f, [(s0, 0), (s1, 0), (s1, TC), (s0, TC)], COLD, 0.75)
    area(c, f, [(s0, TC), (s1, TC), (s1, TH), (s0, TH)], WORK, 0.7)
    c.path([f(s0, 0), f(s0, TH), f(s1, TH), f(s1, 0)], color=HEAT, width=1.6)
    c.segment(f(s0, TC), f(s1, TC), color=COLD, width=1.6)
    m = (s0 + s1) / 2
    say(c, *f(m, 430), "work", WORK)
    say(c, *f(m, 370), "1153 J", WORK)
    say(c, *f(m, 180), "to the cold bath", COLD)
    say(c, *f(m, 120), "1729 J", COLD)
    x = f(s1 + 0.35, 0)[0]
    c.brace((x, f(0, TH)[1]), (x, f(0, 0)[1]), "")
    say(c, x + 0.4, f(0, 280)[1], "from the hot bath", HEAT, "right", gap=0)
    say(c, x + 0.4, f(0, 220)[1], "2882 J", HEAT, "right", gap=0)
