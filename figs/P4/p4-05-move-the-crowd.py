"""P4, Chapter 5, fig:war-move-the-crowd. The still picture of interactive/move-the-crowd: a limit of 15 kJ/mol at 600 K, beside 300 K."""

from _p4_05 import COLD, FULL, INK, READY, WARM, R, area, frame, math, np, page, text

from chb.figlib import figure

H, E0, T = 2.8, 15.0, 600.0
RT, RT0 = R * T / 1e3, R * 300 / 1e3
SHARE, SHARE0 = math.exp(-E0 / RT), math.exp(-E0 / RT0)
assert f"{100 * SHARE:.1f} {100 * SHARE0:.2f} {RT:.1f} {E0 + RT:.1f}" == "4.9 0.24 5.0 20.0"


@figure("p4-05-move-the-crowd", size=(FULL, H), kind="graph",
        alt="The spread of the energies at 600 kelvin and, thin, at 300 kelvin. The part above the limit of 15 kilojoules per mole is filled: 4.9 percent of all. The mean of all is at 5.0 "
            "and the mean of the filled part at 20.0; the distance is 15.")
def crowd(c):
    page(c, FULL, H)
    f = frame(c, (0, 40), (0, 0.42), (0.9, 1.1, 9.3, 6.2))
    f.axes("E", r"\mathrm{share\ per\ kJ/mol}", r"\mathrm{kJ/mol}", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.1, 0.2, 0.3, 0.4), over=0.25)
    p = lambda e, rt: math.exp(-e / rt) / rt                # noqa: E731
    e = np.linspace(E0, 40, 60)
    area(c, f, [(E0, 0), *[(v, p(v, RT)) for v in e], (40, 0)], READY, 0.45)
    text(c, *f(24, 0.075), "these react", READY, "right", gap=3, size="footnotesize")
    c.arrow(f(24, 0.07), f(17.2, 0.006), color=READY, width=0.7)
    f.curve(lambda v: p(v, RT0), 0, 40, color=COLD, width=0.9)
    f.curve(lambda v: p(v, RT), 0, 40, color=WARM, width=1.6)
    text(c, *f(0.9, p(0.9, RT0)), "300 K", COLD, "right", gap=8, size="footnotesize")
    text(c, *f(9.5, p(9.5, RT)), "600 K", WARM, "above right", gap=2, size="footnotesize")
    c.segment(f(E0, 0), f(E0, 0.13), color=INK, width=1.0, dash="dashed")
    text(c, *f(E0, 0.13), r"limit $E_0$", INK, "above", gap=3, size="footnotesize")
    for v, col in ((RT, WARM), (E0 + RT, READY)):
        c.segment(f(v, 0), f(v, 0.215), color=col, width=0.8)
    c.arrow(f(RT, 0.21), f(E0 + RT, 0.21), color=INK, width=0.9)
    c.arrow(f(E0 + RT, 0.21), f(RT, 0.21), color=INK, width=0.9)
    text(c, *f(E0 / 2 + RT, 0.21), "15 kJ/mol between the means", INK, "above", gap=3, size="footnotesize")
    x = 10.35
    for y, a, b, col in ((5.4, "mean of all", "5.0 kJ/mol", WARM), (4.1, "mean of those that react", "20.0 kJ/mol", READY), (2.8, "share that is ready", r"4.9\,\%", READY)):
        text(c, x, y, a, "muted", "right", gap=0, size="footnotesize")
        text(c, x, y - 0.48, b, col, "right", gap=0)
