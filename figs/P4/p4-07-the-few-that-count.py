"""P4, Chapter 7, fig:hit-few. How the energy along the line is spread over the meetings at 25 °C."""

from _p4_07 import INK, MODEL, ONE, READY, WIDE, area, frame, label, math, np, page, rt, share

from chb.figlib import figure

H = 2.6
assert share(12) < 0.01 and round(rt(), 1) == 2.5


@figure("p4-07-the-few-that-count", size=(WIDE, H), kind="graph",
        alt="A curve that falls from its highest value at zero. The mean is marked at 2.5 kJ/mol. The part above 12 kJ/mol is filled and is less than one "
            "percent of the area.")
def the_few_that_count(c):
    page(c, WIDE, H)
    k = rt()
    f = frame(c, (0, 20), (0, 0.42), (1.45, 1.0, 10.0, 5.7))
    f.axes(r"\varepsilon_\mathrm{line}", r"\mathrm{share\ per\ kJ/mol}", r"\mathrm{kJ/mol}", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.1, 0.2, 0.3, 0.4), over=0.25)
    ys = np.linspace(0, 12, 60)
    area(c, f, [(0, 0), *[(y, math.exp(-y / k) / k) for y in ys], (12, 0)], ONE, 0.85)
    ys = np.linspace(12, 20, 30)
    area(c, f, [(12, 0), *[(y, math.exp(-y / k) / k) for y in ys], (20, 0)], READY, 0.2)
    f.curve(lambda y: math.exp(-y / k) / k, 0, 20, color=INK, width=1.7)
    c.segment(f(k, 0), f(k, 0.27), color=MODEL, width=1.0, dash="dashed")
    label(c, *f(k, 0.27), r"the mean, $RT=2.5$ kJ/mol", MODEL, gap=4)
    c.segment(f(12, 0), f(12, 0.13), color=READY, width=1.0, dash="dashed")
    label(c, *f(12, 0.15), "above 12 kJ/mol:", READY)
    label(c, *f(12, 0.115), "less than one in a hundred", READY, gap=4)
