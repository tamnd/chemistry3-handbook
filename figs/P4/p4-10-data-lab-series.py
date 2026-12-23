"""P4, Chapter 10, fig:whl-data-lab-series. Series 1 and series 3 of 1907 with the law, and without its brake."""

from _p4_10 import FORWARD, FULL, GREY, SERIES, USED, dots, frame, law, np, page

from chb.figlib import figure


def distance(n, ten):
    a, b, ts, xs = SERIES[n]
    run = law(a, b, ten=ten, end=200)
    return float(np.max(np.abs(np.interp(ts, *run) - xs)))


assert distance(1, None) > 0.02 and distance(3, None) < distance(1, None)


@figure("p4-10-data-lab-series", size=(FULL, 2.75), kind="graph",
        alt="Two graphs of the reacted part x against the time. Left, series 1, eight points up to 0.26: the full line of the law goes through "
            "them and the dashed line without the brake is above them. Right, series 3, eight points up to 0.25: the two lines are closer.")
def lab(c):
    page(c, FULL, 2.75)
    for x0, n, words in ((1.05, 1, "series 1, little bromine"), (8.1, 3, "series 3, much bromine")):
        a, b, ts, xs = SERIES[n]
        f = frame(c, (0, 200), (0, 0.3), (x0, 0.95, x0 + 4.5, 5.6))
        f.axes("t", "x", "min", "", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.1, 0.2, 0.3), over=0.25)
        end = float(ts[-1])
        for ten, colour, dash in ((None, GREY, "dashed"), (10.0, FORWARD, None)):
            t, x = law(a, b, ten=ten, end=end)
            f.curve((t[::25], x[::25]), color=colour, **({"dash": dash} if dash else {}))
        dots(c, f, ts, xs, color=USED, r=2.2)
        c.text((x0 + 2.4, 6.5), words, pos="center")
    c.text((3.75, 1.75), "without the brake", pos="right", gap=0, color=GREY)
    c.segment((3.1, 1.75), (3.65, 1.75), color=GREY, width=1.2, dash="dashed")
