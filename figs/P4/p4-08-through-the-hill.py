"""P4, Chapter 8, fig:pas-through-the-hill. The line of Arrhenius for H + H2: the count and the quantum computation."""

from _p4_08 import BACK, COUNT, FLASK, FULL, INK, PASS, QUANTUM, WAY, dots, frame, math, page, text, through

from chb.figlib import figure

H = 3.0


@figure("p4-08-through-the-hill", size=(FULL, H), kind="graph",
        alt="The logarithm of the constant against 1000 over T from 0.7 to 5. The thin line of the count falls almost straight to ten to the minus 19.4. The thick quantum line leaves it near 2, bends, "
            "and ends at ten to the minus 17.7. Eight dots lie between 2.2 and 3.3 at the thick line.")
def tunnel(c):
    page(c, FULL, H)
    f = frame(c, (0.5, 5.2), (-20, -10), (1.5, 0.95, 11.2, 6.45))
    f.axes("1000/T", "k", r"\mathrm{K^{-1}}", r"\mathrm{cm^3/s}", xticks=(1, 2, 3, 4, 5), yticks=(-20, -18, -16, -14, -12, -10), yticklabels=[rf"10^{{{n}}}" for n in (-20, -18, -16, -14, -12, -10)], over=0.25)
    count, line = through(COUNT), through(QUANTUM)
    f.curve(lambda x: count(1000 / x), 1 / 1.5, 5, color=PASS, width=1.0)
    f.curve(lambda x: line(1000 / x), 1 / 1.5, 5, color=WAY, width=2.6)
    dots(c, f, [1000 / t for t in FLASK], [math.log10(k) for k in FLASK.values()], INK, 2.0)
    c.arrow(f(4.7, count(1000 / 4.7)), f(4.7, line(1000 / 4.7) - 0.12), color=BACK, width=1.4)
    text(c, *f(4.78, -18.35), "tunnel", BACK, "right", gap=0)
    text(c, *f(3.0, -17.9), "the count", PASS, "left", gap=0)
    text(c, *f(3.45, -15.3), "quantum computation", WAY, "right", gap=0)
    text(c, *f(2.5, -13.4), "measured in 1965", INK, "right", gap=0)
    for x, t in ((2, "500 K"), (10 / 3, "300 K"), (5, "200 K")):
        c.segment(f(x, -10), f(x, -9.8), color="muted", width=0.8)
        c.text(f(x, -9.8), t, pos="above", gap=2, color="muted")
