"""F2, Chapter 8, fig:dis-two-flat-lines. Two mixtures of two liquids: far apart (a computation) and 30 degrees apart (Young 1903, Table 36)."""

from _f2_08 import BENZENE, TOLUENE, one_distillation, young_curve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOW, HIGH = 60.0, 180.0
FAR = one_distillation(0.5, LOW + 273.15, HIGH + 273.15)


def at(share):
    return min(FAR, key=lambda p: abs(p[0] - share))[1]


assert at(0.0) < 65 and at(0.35) < 74 and at(0.65) > 165       # two steps


@figure("f2-08-two-flat-lines", size=(FULL, 2.8), panels=2, share=False, kind="graph",
        alt="Two graphs of the temperature at the arm against the share that has come over. In the first the line stays a little above 60 degrees, rises steeply near the middle and stays "
            "near 180 degrees. In the second it starts at 86 degrees, climbs all the time and ends at 110.6 degrees, and there is no flat part at 80.2 degrees.")
def two(a, b):
    f = ph.Frame(a, (0, 105), (40, 200), box=(0, 0, 5.4, 4.2))
    f.axes("", "", "%", "", xticks=(0, 50, 100), yticks=(60, 120, 180), xticklabels=("0", "50", "100"), yticklabels=("60", "120", "180"))
    a.caption = "120 °C apart, computed"
    a.text(f(105, 40) + (0, -0.75), "share collected, \\%", pos="left")
    a.text(f(0, 200) + (0.1, 0.25), "°C", pos="right")
    for t in (LOW, HIGH):
        a.helper(f(0, t), f(105, t))
    a.curve([f(100 * s, t) for s, t, _ in FAR[::20]], color="series1", width=1.4)
    g = ph.Frame(b, (0, 105), (76, 116), box=(0, 0, 5.4, 4.2))
    g.axes("", "", "%", "", xticks=(0, 50, 100), yticks=(80, 90, 100, 110), xticklabels=("0", "50", "100"), yticklabels=("80", "90", "100", "110"))
    b.caption = "30 °C apart, measured"
    b.text(g(105, 76) + (0, -0.75), "share collected, \\%", pos="left")
    b.text(g(0, 116) + (0.1, 0.25), "°C", pos="right")
    for t, name, where in ((BENZENE, "benzene", "below"), (TOLUENE, "toluene", "above")):
        b.helper(g(0, t), g(105, t))
        b.text(g(62 if where == "below" else 30, t), name, pos=where, color="muted")
    pts = [(100 * m / 199.25, t) for m, t in young_curve()]
    b.curve([g(*p) for p in pts], color="series1", width=1.4)
    for p in pts:
        b.circle(g(*p), 0.08, fill="series1", color="series1", width=0.4)
