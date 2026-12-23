"""P4, Chapter 7, fig:hit-tail. The energy along the line at 25 and at 35 °C, with a window on the tail near 50 kJ/mol."""

from _p4_07 import COLD, ROOM, WARM, WIDE, area, frame, label, math, np, page, rt, share

from chb.figlib import figure

H = 2.85
def h(e, t):
    return math.exp(-e / rt(t)) / rt(t)
HOT, MORE = 308.15, 2e8
assert 1.8 < h(50, HOT) / h(50, ROOM) < 2.0


@figure("p4-07-tail-at-two-temperatures", size=(WIDE, H), kind="graph",
        alt="Two falling curves for 25 and 35 degrees that are nearly one. A small window shows both near 50 kJ/mol, 200 million times taller. There the "
            "curve for 35 degrees is twice as high.")
def tail_at_two_temperatures(c):
    page(c, WIDE, H)
    f = frame(c, (0, 60), (0, 0.42), (1.45, 1.0, 10.0, 6.1))
    f.axes(r"\varepsilon_\mathrm{line}", r"\mathrm{share\ per\ kJ/mol}", r"\mathrm{kJ/mol}", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 0.1, 0.2, 0.3, 0.4),
           over=0.25, grid=False)
    f.curve(lambda e: h(e, ROOM), 0, 60, color=COLD, width=1.5)
    f.curve(lambda e: h(e, HOT), 0, 60, color=WARM, width=1.5)
    c.rounded_rect(4.3, 2.35, 10.05, 6.0, 0.08, color="muted", width=0.7, fill="white")
    g = frame(c, (48, 60), (0, 0.45), (5.0, 3.0, 9.6, 5.1))
    for t, col in ((HOT, WARM), (ROOM, COLD)):
        es = np.linspace(50, 60, 40)
        area(c, g, [(50, 0), *[(e, MORE * h(e, t)) for e in es], (60, 0)], col, 0.7 if col == WARM else 0.45)
        g.curve(lambda e, t=t: MORE * h(e, t), 48, 60, color=col, width=1.6)
    c.arrow(g(48, 0), (9.85, 3.0), width=0.7)
    for e in (48, 50, 52, 54, 56, 58, 60):
        c.tick(g(e, 0), (0, -1))
        label(c, *g(e, 0), str(e), "ink", "below", 4)
    label(c, 9.9, 5.65, "the tail, 200 million times taller", "muted", "left")
    label(c, *g(51.6, 0.31), "35 °C", WARM)
    label(c, *g(48.1, 0.1), "25 °C", COLD)
    c.segment(f(48, 0.004), (5.6, 2.35), color="muted", width=0.5)
    c.segment(f(60, 0.004), (9.9, 2.35), color="muted", width=0.5)
