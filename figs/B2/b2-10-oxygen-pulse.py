"""B2, Chapter 10, fig:rsp-oxygen-pulse. A model: a little oxygen comes to four loaded carriers."""

from _b2_10 import ELECTRON, GREY, IRON, NAD, OXYGEN, Q, SMALL, Plot, lines, oxygen, page, pulse, rect, say, tint
from chb.figlib import BACK, FULL, figure

H = 3.2


@figure("b2-10-oxygen-pulse", size=(FULL, H), kind="graph",
        alt="Loaded share in percent against time in mean hops. At time 0 all four curves are near 100. The last haem falls first and deepest, then "
            "cytochrome c, then Q, and NAD last and least. A grey area shows the oxygen, which runs out. After that the curves rise again to nearly "
            "100.")
def draw(c):
    page(c, FULL, H)
    t, y = pulse()
    end = max(t)
    p = Plot(c, (1.35, 1.5, 10.3, 7.0), (0, end), (0, 100))
    top = max(y["oxygen_electrons"])
    gas = [100 * v / top for v in y["oxygen_electrons"]]
    c.polygon([p.at(0, 0)] + [p.at(a, b) for a, b in zip(t, gas, strict=True)] + [p.at(end, 0)], fill=tint(GREY, 0.82), color=None, layer=BACK)
    p.axes(range(0, int(end) + 1, 2 if end < 13 else 5), range(0, 101, 20), "time, mean hops", r"loaded share, \%")
    INKS = {"NAD": ELECTRON, "Q": "#7C3AED", "cytochrome_c": IRON, "last_haem": OXYGEN}
    for (k, ink), w in zip(INKS.items(), ("NAD", "Q", r"cytochrome \textit{c}", "the last haem"), strict=True):
        v = [min(100, 100 * u if max(y[k]) <= 1.01 else u) for u in y[k]]
        p.points(t, v, ink, 1.8)
        j = min(range(len(v)), key=lambda i: v[i])
        p.dots([t[j]], [v[j]], 2.0, ink)
    for j, (k, w) in enumerate(zip(INKS, ("NAD", "Q", r"cytochrome \textit{c}", "the last haem"), strict=True)):
        c.segment((10.6, 6.6 - 0.55 * j), (11.05, 6.6 - 0.55 * j), color=INKS[k], width=2.0)
        say(c, 11.15, 6.6 - 0.55 * j, w, "right")
    rect(c, 10.6, 4.2, 11.05, 4.5, tint(GREY, 0.82))
    say(c, 11.15, 4.35, "oxygen left", "right")
    lines(c, 10.6, 3.4, ("a dot: the lowest", "place of a curve"), "right", "mutedtext", SMALL)
