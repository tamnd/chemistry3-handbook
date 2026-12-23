"""P4, Chapter 8, fig:pas-computed-and-measured. The constant of H + H2 against the temperature: count, quantum computation, flask."""

from _p4_08 import COUNT, FLASK, FULL, INK, PASS, QUANTUM, WAY, dots, frame, math, page, text, through

from chb.figlib import figure

H = 2.95
T = (200, 300, 500, 700, 1000, 1500)


@figure("p4-08-computed-and-measured", size=(FULL, H), kind="graph",
        alt="The logarithm of the constant from ten to the minus 20 to ten to the minus 10 against the temperature from 200 to 1500 kelvin. A thin line, the count, and a thick line, the quantum "
            "computation, meet above 1000 kelvin. In the cold the count is lower, by a factor of 50 at 200 kelvin. Eight dots between 301 and 444 kelvin lie at the thick line.")
def constant_of_exchange(c):
    page(c, FULL, H)
    f = frame(c, (math.log10(190), math.log10(1600)), (-20, -10), (1.5, 0.95, 11.7, 6.4))
    f.axes("T", "k", r"\mathrm{K}", r"\mathrm{cm^3/s}", xticks=[math.log10(t) for t in T], yticks=(-20, -18, -16, -14, -12, -10), xticklabels=[str(t) for t in T],
           yticklabels=[rf"10^{{{n}}}" for n in (-20, -18, -16, -14, -12, -10)], over=0.25)
    for pts, k, w in ((COUNT, PASS, 1.0), (QUANTUM, WAY, 2.6)):
        g = through(pts)
        f.curve(lambda x, g=g: g(10 ** x), math.log10(200), math.log10(1500), color=k, width=w)
    dots(c, f, [math.log10(t) for t in FLASK], [math.log10(k) for k in FLASK.values()], INK, 2.0)
    text(c, *f(math.log10(285), -18.6), "the count", PASS, "right", gap=0)
    text(c, *f(math.log10(208), -14.5), "quantum computation", WAY, "right", gap=0)
    text(c, *f(math.log10(430), -15.1), "measured in 1965", INK, "right", gap=0)
