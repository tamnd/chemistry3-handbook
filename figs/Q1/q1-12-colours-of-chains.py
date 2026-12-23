"""Q1, Chapter 12, fig:huc-colours-of-chains. The energy of the light against the gap at the border for four chains."""

from _q1_12 import FULL, GAIN, GREY, KINETIC, STRUT, chain, frame, np, page, solve

from chb.figlib import figure

NM = {2: 171, 4: 217, 6: 252, 8: 304}            # LibreTexts for ethene, the table of Wikipedia for the others
NAME = {2: "ethene", 4: "butadiene", 6: "hexatriene", 8: "octatetraene"}


@figure("q1-12-colours-of-chains", size=(FULL, 3.0), kind="graph",
        alt="A graph of energy in electronvolts, 0 to 8, against the gap in units of beta, 0 to 2.2. Four points: 7.25 at 2, 5.71 at 1.236, 4.92 at 0.890 and 4.08 at 0.695. A steep "
            "dashed line through zero passes the first point and stays below the others. A flat dashed line through zero with the beta of heat lies far below all points.")
def colours(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 2.3), (0, 8), (1.4, 1.2, 12.0, 6.75))
    f.axes(r"\text{gap}/|\beta|", "E", "", r"\mathrm{eV}", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 2, 4, 6, 8))
    t = np.array([0, 2.12])
    heat, light = 75.2 / 96.485, 1239.84 / 171 / 2
    assert round(heat, 2) == 0.78 and round(light, 2) == 3.63
    f.curve((t, light * t), color=KINETIC, width=1.2, dash="dashed")
    f.curve((t, heat * t), color=GAIN, width=1.2, dash="dashed")
    c.text(tuple(f(1.55, 4.75)), STRUT + "light of ethene, 3.63 eV", pos="right", gap=0, color=KINETIC, size="footnotesize")
    c.text(tuple(f(1.38, 0.55)), STRUT + "heat of benzene, 0.78 eV", pos="right", gap=0, color=GAIN, size="footnotesize")
    got = []
    for n, nm in NM.items():
        x = solve(n, chain(n))[0]
        gap, e = x[n // 2 - 1] - x[n // 2], 1239.84 / nm
        got.append((round(gap, 3), round(e, 2)))
        f.point(gap, e, color=GREY, r=3.4)
        c.text(tuple(f(gap, e)), STRUT + NAME[n], pos="above left", gap=4, size="footnotesize")
    assert got == [(2.0, 7.25), (1.236, 5.71), (0.89, 4.92), (0.695, 4.08)], got
