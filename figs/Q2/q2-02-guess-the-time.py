"""Q2, Chapter 2, fig:lev-guess-time, the still picture. Data: data/Q2/chain-times, times.csv."""
from _q2_02 import COLOUR, FULL, STRUT, computed, figure, frame, math, page
from _q2_02_shop import POWERS, chain_line

NICE = ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (3.156e7, "1 year"))


def count(n):
    return 24 * n + 10        # functions of a chain with n carbon atoms in def2-SVP: 14 for each C, 5 for each H


@figure("q2-02-guess-the-time", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph with the number of carbon atoms from 1 to 40 to the right and the processor time from less than one second to more than a year upwards. Five methods have open circles for one to five carbon atoms and a dashed "
            "line that goes on to forty. The dashed lines spread far apart, and that of CCSD(T) is far above all others.")
def guess(c):
    page(c, FULL, 3.2)
    lines = {m: chain_line(m) for m in POWERS}
    top = max(line(count(40)) for _, line in lines.values())
    low, high = math.floor(min(math.log10(t) for p, _ in lines.values() for _, t in p)), math.ceil(math.log10(top))
    f = frame(c, (math.log10(30), math.log10(1100)), (low, high), (1.6, 1.2, 10.9, 7.4))
    f.axes("", "", grid=False, xticks=[], xticklabels=[], yticks=[], yticklabels=[])
    for t, word in NICE:
        if low <= math.log10(t) <= high:
            y = f(0, math.log10(t))[1]
            c.segment((1.6, y), (10.9, y), color="light", width=0.8)
            c.text((1.5, y), STRUT + word, pos="left", gap=0, size="footnotesize")
    for n in (1, 2, 4, 6, 10, 20, 40):
        x = f(math.log10(count(n)), 0)[0]
        c.tick((x, 1.2), (0, 1))
        c.label((x, 1.2), str(n), pos="below", size="footnotesize", gap=2.6, math=False, tick=True)
    ends = []
    for m, (points, line) in lines.items():
        c.path([f(math.log10(k), math.log10(line(k))) for k in (count(4), count(40))], color=COLOUR[m], width=1.1, dash="dashed")
        for k, t in points:
            computed(c, f(math.log10(k), math.log10(t)), COLOUR[m], r=2.2)
        ends.append([f(0, math.log10(line(count(40))))[1], m])
    ends.sort()
    for i in range(1, len(ends)):
        ends[i][0] = max(ends[i][0], ends[i - 1][0] + 0.42)
    for y, m in ends:
        c.text((11.0, y), STRUT + m, pos="right", gap=0, color=COLOUR[m])
    c.text((0.05, 7.8), STRUT + "processor time of one energy in def2-SVP", pos="right", gap=0)
    c.text((6.2, 0.25), STRUT + "number of carbon atoms")
