"""P4, Chapter 5, fig:war-those-that-react. The energies of all molecules, and of those with at least 50 kJ/mol, at 25 °C."""

from _p4_05 import FULL, INK, READY, USED, R, math, page, text, tint

from chb.figlib import FILL, figure

H, RT, E0 = 2.8, R * 298.15 / 1e3, 50.0
assert f"{RT:.1f} {E0 + RT:.1f}" == "2.5 52.5" and f"{math.exp(E0 / RT):.0e}" == "6e+08"
X0, Y0, KX, KY = 0.9, 1.15, 0.262, 4.3                      # cm; the axis is cut from 20 to 45
px = lambda e: X0 + KX * (e if e <= 20 else e - 45 + 23)    # noqa: E731


@figure("p4-05-energies-of-those-that-react", size=(FULL, H), kind="graph",
        alt="Two falling curves with the same shape on one axis of energy that is cut between 20 and 45 kilojoules per mole. All molecules begin at 0 and have their mean at 2.5. "
            "Those that react begin at 50 and have their mean at 52.5. An arrow between the two means is 50 long.")
def two(c):
    page(c, FULL, H)
    for a, b in ((0, 20), (45, 70)):
        c.segment((px(a), Y0), (px(b), Y0), width=0.9)
    c.arrow((px(69), Y0), (px(71.2), Y0), width=0.9)
    for x in (px(20) + 0.12, px(45) - 0.12):
        c.segment((x - 0.1, Y0 - 0.2), (x + 0.1, Y0 + 0.2), width=0.8)
    for e in (0, 5, 10, 15, 50, 55, 60, 65):
        c.tick((px(e), Y0), (0, -1))
        text(c, px(e), Y0, str(e), "ink", "below", gap=6, size="footnotesize")
    text(c, px(70), 0.35, "energy (kJ/mol)", "ink", "left", gap=0, size="footnotesize")
    for start, end, col in ((0, 20, USED), (E0, 70, READY)):
        pts = [(px(start + (end - start) * i / 100), Y0 + KY * math.exp(-(end - start) * i / 100 / RT)) for i in range(101)]
        c.path([(px(start), Y0), *pts, (px(end), Y0)], closed=True, color=None, fill=tint(col, 0.75), layer=FILL)
        c.path([(px(start), Y0), *pts], color=col, width=1.4)
        m = start + RT
        c.segment((px(m), Y0), (px(m), 5.75), color=col, width=0.9, dash="dashed")
        text(c, px(m), 0.32, "mean " + f"{m:.1f}", col, size="footnotesize")
    c.arrow((px(RT), 5.6), (px(E0 + RT), 5.6), color=INK, width=1.0)
    c.arrow((px(E0 + RT), 5.6), (px(RT), 5.6), color=INK, width=1.0)
    text(c, (px(RT) + px(E0 + RT)) / 2, 5.6, r"$E_\mathrm{a} = 50$ kJ/mol", INK, "above", gap=4)
    text(c, px(RT), 4.1, "all molecules", USED, "right", gap=7)
    text(c, px(E0 + RT), 4.1, "those that react", READY, "right", gap=7)
    text(c, px(E0 + RT), 3.6, r"one in $6 \times 10^8$", READY, "right", gap=7, size="footnotesize")
