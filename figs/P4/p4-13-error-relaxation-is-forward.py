"""P4, Chapter 13, fig:jum-error-relaxation-is-forward. The forward step only, and both steps."""

from _p4_13 import BACK, FORWARD, FULL, frame, page, rate_home

from chb.figlib import figure

assert round(rate_home(1e-4) / rate_home(1e-4, kb=0)) == 11 and rate_home(1e-3, kb=0) == rate_home(0)


@figure("p4-13-error-relaxation-is-forward", size=(FULL, 2.75), kind="graph",
        alt="One over tau against the sum of A and B up to 2 millimoles in a litre. The dashed line starts at zero. The full line runs parallel to it, 1000 per second higher. At 1.0 the forward part is as large as the way back.")
def forward(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 2), (0, 3000), (1.5, 1.05, 9.6, 5.95))
    f.axes("[\\mathrm{A}] + [\\mathrm{B}]", "1/\\tau", "mmol/L", "1/s", xticks=(0, 0.5, 1.0, 1.5, 2.0), yticks=(0, 1000, 2000, 3000),
           yticklabels=["0", "1{,}000", "2{,}000", "3{,}000"], over=0.3)
    f.curve(lambda s: rate_home(s / 1000, kb=0), 0, 2, color=BACK, width=1.6, dash="dashed")
    f.curve(lambda s: rate_home(s / 1000), 0, 2, color=FORWARD, width=2.2)
    c.path([tuple(f(1.0, 0)), tuple(f(1.0, 2000))], color="muted", width=0.9, dash="dashed")
    c.path([tuple(f(0.1, 130)), tuple(f(0.1, 1070))], color="ink", width=1.3, arrow="<->")
    c.text(f(0.13, 790), "the way back", pos="right", gap=0)
    c.text(f(0.62, 2150), "both steps", pos="center", color=FORWARD)
    c.text(f(1.3, 700), "forward only", pos="right", gap=0, color=BACK)
    c.text(f(1.03, 280), "here both parts are equal", pos="right", gap=0, color="muted")
