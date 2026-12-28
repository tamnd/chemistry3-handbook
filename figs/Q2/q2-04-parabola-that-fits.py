"""Q2, Chapter 4, fig:min-parabola. The energy of water while one bond is pulled, and the parabola from the point at 100 pm."""
from _q2_04 import BAD, BOHR, FULL, HF, STRUT, computed, figure, frame, lines, np, page, rows


@figure("q2-04-parabola-that-fits", size=(FULL, 3.0), kind="graph",
        alt="A curve of the energy against the bond length from 84 to 118 pm, with its lowest place at 94.6 pm. A dashed parabola touches it at 100 pm and has its own lowest place at 93.5 pm. Away from 100 pm the two part: on the right the parabola rises faster, on the left the curve does.")
def chart(c):
    page(c, FULL, 3.0)
    r = [(float(q["length_pm"]), float(q["energy_Eh"]), float(q["slope_Eh_per_bohr"])) for q in rows("Q2", "walks", "extract", "one-bond.csv")]
    x, e, g = (np.array(v) for v in zip(*r, strict=True))
    i = int(np.where(x == 100)[0][0])
    b = (g[i + 1] - g[i - 1]) / (x[i + 1] - x[i - 1]) * BOHR
    para = lambda u: e[i] + g[i] * (u - 100) / BOHR + b / 2 * ((u - 100) / BOHR) ** 2
    low = 100 - g[i] / b * BOHR
    near = (x >= 90) & (x <= 100)
    curve = 95 + next(z.real for z in np.roots(np.polyfit(x[near] - 95, g[near], 4)) if abs(z) < 3 and abs(z.imag) < 1e-9)
    assert round(low, 1) == 93.5 and round(curve, 1) == 94.6
    f = frame(c, (83, 119), (-76.0285, -75.985), (1.95, 1.2, 12.9, 6.9))
    f.axes("", "", xticks=(85, 90, 95, 100, 105, 110, 115), yticks=(-76.02, -76.01, -76.00, -75.99), yticklabels=("−76.02", "−76.01", "−76.00", "−75.99"), grid=True, over=0)
    lines(c, 7.4, 0.42, "bond length, pm")
    c.text((1.95, 7.2), STRUT + "energy, $E_\\mathrm{h}$", pos="right", gap=0)
    keep = (x >= 84) & (x <= 116)
    f.curve((x[keep], e[keep]), color=HF, width=2.0)
    us = np.linspace(84, 114.4, 80)
    f.curve((us, para(us)), color=BAD, width=1.5, dash="dashed")
    c.point(f(100, e[i]), color="ink", r=3.0)
    c.text(f(100, e[i]) + (0.25, -0.15), STRUT + "you stand here", pos="right", gap=0, halo=True)
    for at, v, words, dx, color in ((low, para(low), "93.5", -0.45, BAD), (curve, float(np.polyval(np.polyfit(x[near] - 95, e[near], 5), curve - 95)), "94.6", 0.45, HF)):
        p = f(at, v)
        computed(c, p, color, r=2.4)
        c.text((p[0] + dx, p[1] + 0.42), STRUT + words, gap=0, color=color, halo=True)
    c.text(f(111.5, -75.9885), STRUT + "parabola", pos="left", gap=0, color=BAD, halo=True)
    c.text(f(108.5, -76.0135), STRUT + "energy of water", pos="right", gap=0, color=HF, halo=True)
