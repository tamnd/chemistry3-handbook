"""P4, Chapter 7, fig:hit-dial. All meetings in a millilitre of nitrogen against the pressure, both on powers of ten."""

from _p4_07 import ALL, INK, MODEL, READY, WIDE, bar, frame, label, math, page

from chb.figlib import figure

H = 2.65
def z(p):
    return ALL * (p * 1e5 / 101325) ** 2
assert round(math.log10(z(1e-6))) == 17


@figure("p4-07-all-meetings-dial", size=(WIDE, H), kind="graph",
        alt="A straight line on two scales of powers of ten. At 1 bar there are nearly ten to the 29 meetings per second in one millilitre, and at a "
            "millionth of a bar nearly ten to the 17. One step to the left goes two steps down.")
def all_meetings_dial(c):
    page(c, WIDE, H)
    f = frame(c, (-6, 1), (15, 31), (1.75, 1.0, 9.6, 5.9))
    f.axes("p", r"\mathrm{meetings\ in\ 1\ mL}", r"\mathrm{bar}", r"\mathrm{s}^{-1}", xticks=(-6, -4, -2, 0), yticks=(16, 20, 24, 28), over=0.25,
           xticklabels=("10^{-6}", "10^{-4}", "0.01", "1"), yticklabels=tuple(f"10^{{{i}}}" for i in (16, 20, 24, 28)))
    f.curve(lambda q: math.log10(z(10 ** q)), -6, 0.9, color=MODEL, width=1.8)
    c.point(f(0, math.log10(z(1))), color=INK, r=2.4)
    label(c, *f(0, math.log10(z(1))), "your room", INK, "left", 8)
    c.point(f(-6, math.log10(z(1e-6))), color=INK, r=2.4)
    label(c, *f(-5.6, 15.5), r"a millionth of the pressure, still $10^{17}$", INK)
    a, b, d = f(-3, math.log10(z(1e-3))), f(-4, math.log10(z(1e-3))), f(-4, math.log10(z(1e-4)))
    c.arrow(tuple(a), tuple(b), color=READY, width=1.0)
    c.arrow(tuple(b), tuple(d), color=READY, width=1.0)
    label(c, (a[0] + b[0]) / 2, a[1], "a tenth", READY, "above", 3)
    label(c, b[0], (b[1] + d[1]) / 2, "a hundredth", READY, "left", 4)
