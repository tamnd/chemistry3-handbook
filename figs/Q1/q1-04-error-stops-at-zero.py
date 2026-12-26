"""Q1, Chapter 4, fig:vib-error-stops-at-zero. The average energy of a perfect spring with the numbers of H2 against the temperature, and the wrong line that goes to zero."""

from _q1_04 import GREY, INK, KB, MOLE, MOST, NA, TOTAL, con, cross, frame, math, page, text

from chb.figlib import figure

H = 2.8
STEP = con("H2", "we") * MOLE                                      # kJ/mol
heat = lambda t: KB * NA * t / 1000
mean = lambda t: STEP / 2 + (STEP / (math.exp(STEP / heat(t)) - 1) if t > 60 else 0.0)
assert round(mean(0), 1) == 26.3 and mean(298) - mean(0) < 1e-4 and abs(mean(60000) / heat(60000) - 1) < 0.001


@figure("q1-04-error-stops-at-zero", size=(MOST, H), kind="graph",
        alt="The average energy against the temperature from 0 to 12,000 kelvin. The wrong line, grey and crossed out, falls straight to zero. The right curve comes down beside it, bends, and ends flat at 26.3 kilojoules per mole. "
            "A dashed line marks half a step.")
def zero(c):
    page(c, MOST, H)
    f = frame(c, (0, 12000), (0, 120), (1.2, 0.95, 10.8, 6.1))
    f.axes(r"\mathrm{temperature}", r"\mathrm{energy}", r"\mathrm{K}", r"\mathrm{kJ/mol}", xticks=(0, 3000, 6000, 9000, 12000), xticklabels=["0", "3{,}000", "6{,}000", "9{,}000", "12{,}000"], yticks=(0, 20, 40, 60, 80, 100, 120), over=(0.05, 0.25))
    c.segment(f(0, 0), f(12000, heat(12000)), color=GREY, width=1.6)
    x, y = f(1700, heat(1700))
    cross(c, x - 0.3, y - 0.3, x + 0.3, y + 0.3)
    f.curve(mean, 0, 12000, color=TOTAL, width=2.1)
    c.point(f(0, mean(0)), color=TOTAL, r=2.6)
    text(c, *f(300, 46), "half a step, 26.3", INK, "right", gap=0)
    text(c, *f(8700, 97), "real", TOTAL, "left", gap=0)
    text(c, *f(5200, 34), "wrong", GREY, "right", gap=2)
