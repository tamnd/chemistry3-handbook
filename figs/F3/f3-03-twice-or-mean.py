"""F3, Chapter 3, fig:sca-twice-or-mean. The value that comes twice against the mean of the same results."""

from _f3_03 import MEAN, READ, RESULTS, SPREAD, deviation, mean, percent

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def rounds():
    """Read the results in the order of the table until one value has come twice; then begin a new round."""
    seen, out = [], []
    for v in RESULTS:
        seen.append(v)
        if seen.count(v) == 2:
            out.append((v, mean(seen), len(seen)))
            seen = []
    return out


ROUNDS = rounds()
TWICE, MEANS = [r[0] for r in ROUNDS], [r[1] for r in ROUNDS]
assert len(ROUNDS) == 23 and abs(mean([r[2] for r in ROUNDS]) - 4.35) < 0.01
assert abs(deviation(TWICE) - 2.12) < 0.005 and abs(deviation(MEANS) - 1.38) < 0.005


def dots(f, values, colour, step):
    piled = {}
    for v in sorted(values):
        k = round(v / step)
        n = piled[k] = piled.get(k, 0) + 1
        f.c.point(f(v, n - 0.4), color=colour, r=1.9)


@figure("f3-03-twice-or-mean", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Two dot plots with the same scale from 0.062 to 0.074 percent and 23 dots each. The values that came twice "
            "lie from 0.063 to 0.073 percent. The means of the same rounds lie from 0.064 to 0.0696 percent. Bars show the "
            "standard deviations, 0.0021 and 0.0014 percent.")
def twice_or_mean(c):
    ticks = [62, 64, 66, 68, 70, 72, 74]
    for y0, values, colour, words in ((3.0, TWICE, READ, "the value that came twice"),
                                      (0.0, MEANS, MEAN, "the mean of the same results")):
        f = ph.Frame(c, (61.5, 78.5), (0, 8), box=(0, y0, 10, y0 + 2.4))
        f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks] if y0 == 0 else [""] * 7, yticks=[],
               grid=False, over=(0.2, 0.0), yat=None)
        dots(f, values, colour, 0.5)
        c.text(f(71.6, 7.4), words, pos="right", gap=0, color=colour)
        s = deviation(values)
        a, b = f(74.2, 5.0), f(74.2 + s, 5.0)
        c.segment(tuple(a), tuple(b), color=SPREAD, width=2.0)
        c.label((b[0] + 0.1, b[1]), f"{s / 1000:.4f}" + r"\,\%", pos="right", gap=0, color=SPREAD)
    c.text((10, -0.95), "magnesium found, in percent", pos="left", gap=0)
