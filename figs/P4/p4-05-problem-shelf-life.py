"""P4, Chapter 5, fig:war-problem-shelf-life. 90 days at 40 °C, carried to 20 °C with 75, 85 and 95 kJ/mol."""

from _p4_05 import COLD, LINE, WARM, WIDE, factor, frame, math, page, text

from chb.figlib import figure

H = 2.7
days = lambda e, t: 90 * factor(e, t, 40)                  # noqa: E731
assert [round(days(e, 20), -1) for e in (75, 85, 95)] == [640, 830, 1080]


@figure("p4-05-problem-shelf-life", size=(WIDE, H), kind="graph",
        alt="The time to the same loss, on a logarithmic axis from 50 to 2000 days, against the temperature from 45 down to 15 degrees. One dot at 40 degrees and 90 days. Three lines fan out "
            "from it to 20 degrees, for 75, 85 and 95 kilojoules per mole.")
def shelf(c):
    page(c, WIDE, H)
    lo, hi = math.log10(50), math.log10(2000)
    f = frame(c, (15, 45), (lo, hi), (1.3, 0.95, 8.8, 5.9))
    f.axes("t", r"\mathrm{time\ to\ the\ same\ loss}", r"^\circ\mathrm{C}", r"\mathrm{days}", xticks=(15, 20, 25, 30, 35, 40, 45),
           yticks=[math.log10(v) for v in (50, 100, 200, 500, 1000, 2000)], yticklabels=("50", "100", "200", "500", "1000", "2000"), over=0.25)
    c.segment(f(20, lo), f(20, hi), color=COLD, width=0.9, dash="dashed")
    for e in (75, 85, 95):
        f.curve(lambda t, e=e: math.log10(days(e, t)), 20, 40, color=LINE, width=1.3)
        text(c, *f(20, math.log10(days(e, 20))), str(e), LINE, "left", gap=4)
        c.circle(f(20, math.log10(days(e, 20))), 0.08, n=24, color=COLD, fill="white", width=1.0)
    c.point(f(40, math.log10(90)), color=WARM, r=2.6)
    text(c, *f(40, math.log10(90)), "90 days", WARM, "above right", gap=4)
    text(c, *f(20.3, lo + 0.12), "the shelf", COLD, "right", gap=3, size="footnotesize")
