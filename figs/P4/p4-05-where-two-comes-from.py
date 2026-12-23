"""P4, Chapter 5, fig:war-where-two. The half-life at 25 °C against the barrier, A = 10^13 per second: what people can watch."""

from _p4_05 import FULL, INK, LINE, READY, ZERO, R, area, factor, frame, math, page, text

from chb.figlib import figure

H = 2.9
half = lambda e: math.log10(math.log(2) / 1e13) + e * 1e3 / R / (25 + ZERO) / math.log(10)     # noqa: E731
barrier = lambda s: (math.log10(s) - math.log10(math.log(2) / 1e13)) * R * (25 + ZERO) * math.log(10) / 1e3     # noqa: E731
MONTH = 30 * 86400
LOW, HIGH = barrier(1), barrier(MONTH)
assert round(LOW) == 75 and round(HIGH) == 112 and [round(factor(e, 25, 35), 1) for e in (LOW, HIGH)] == [2.7, 4.3]


@figure("p4-05-where-two-comes-from", size=(FULL, H), kind="graph",
        alt="The half-life at 25 degrees on a logarithmic axis against the barrier from 40 to 140 kilojoules per mole. A straight line climbs from a millionth "
            "of a second to a thousand years. A band from one second to one month cuts out the barriers from 75 to 112. Below the band: too fast to watch. Above: nothing seems to happen.")
def where(c):
    page(c, FULL, H)
    f = frame(c, (40, 140), (-7, 11), (2.3, 0.95, 9.2, 6.6))
    f.axes(r"E", r"\mathrm{time\ for\ half,\ at\ 25\,^\circ C}", r"\mathrm{kJ/mol}", "", xticks=(40, 60, 80, 100, 120, 140),
           yticks=(-6, -3, 0, math.log10(60), math.log10(3600), math.log10(86400), math.log10(MONTH), math.log10(3.156e7), math.log10(3.156e10)),
           yticklabels=(r"1\,\mu\mathrm{s}", r"\mathrm{1\ ms}", r"\mathrm{1\ s}", r"\mathrm{1\ min}", r"\mathrm{1\ h}", r"\mathrm{1\ day}", r"\mathrm{1\ month}", r"\mathrm{1\ year}", r"\mathrm{1000\ years}"),
           over=0.25)
    m = math.log10(MONTH)
    area(c, f, [(40, 0), (140, 0), (140, m), (40, m)], LINE, 0.85)
    f.curve(half, 40.2, 139.5, color=INK, width=1.5)
    for e, y in ((LOW, 0), (HIGH, m)):
        c.segment(f(e, -7), f(e, y), color=READY, width=0.9, dash="dashed")
        c.circle(f(e, y), 0.09, n=30, color=READY, fill="white", width=1.1)
        text(c, *f(e, -6.3), f"{e:.0f}", READY, "right", gap=4)
    for y, w, more in ((9.2, "nothing seems to happen", ""), ((m) / 2, "what people watch", r"ten degrees more: 2.7 to 4.3 times"), (-3.5, "over before you look", "")):
        text(c, 9.45, f(0, y)[1], w, LINE if more else "muted", "right", gap=0)
        if more:
            text(c, 9.45, f(0, y)[1] - 0.5, r"for ten degrees more:", "ink", "right", gap=0, size="footnotesize")
            text(c, 9.45, f(0, y)[1] - 0.95, r"2.7 to 4.3 times", "ink", "right", gap=0, size="footnotesize")
