"""Q2, Chapter 4, fig:min-slope-difference. The energy of water while one bond is pulled, and the slope between two points."""
from _q2_04 import BAD, BOHR, FULL, HF, STRUT, card, computed, figure, frame, lines, np, page, rows


@figure("q2-04-slope-as-a-difference", size=(FULL, 2.9), kind="graph",
        alt="Left, a curve of the energy against the length of one O-H bond, with a lowest place near 95 pm. A small box marks the piece from 97 to 103 pm. Right, this piece enlarged: two points at 98 and 102 pm with a straight line through them, "
            "and a triangle with the sides 4 pm and 0.00395 hartree.")
def chart(c):
    page(c, FULL, 2.9)
    r = [(float(q["length_pm"]), float(q["energy_Eh"]), float(q["slope_Eh_per_bohr"])) for q in rows("Q2", "walks", "extract", "one-bond.csv")]
    x, e = np.array([q[0] for q in r]), np.array([q[1] for q in r])
    at = {q[0]: q for q in r}
    f = frame(c, (78, 132), (-76.03, -75.95), (1.75, 1.25, 6.6, 7.0))
    f.axes("", "", xticks=(80, 100, 120), yticks=(-76.02, -76.00, -75.98, -75.96), yticklabels=("−76.02", "−76.00", "−75.98", "−75.96"), grid=True, over=0)
    c.text((1.75, 7.2), STRUT + "energy, $E_\\mathrm{h}$", pos="right", gap=0)
    lines(c, 4.2, 0.45, "bond length, pm")
    f.curve((x, e), color=HF, width=1.8)
    a, b = f(96.6, -76.0275), f(103.4, -76.019)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color="ink", width=1.0)
    g = frame(c, (96.6, 103.4), (-76.0275, -76.0190), (8.1, 1.25, 13.2, 6.9))
    c.path([a, (b[0], a[1]), (8.1, 1.25)], color="light", width=0.6)
    c.path([(b[0], b[1]), (8.1, 6.9)], color="light", width=0.6)
    card(c, 8.1, 1.25, 13.2, 6.9, color="ink", r=0.02)
    keep = (x > 93) & (x < 107)
    fit = np.polyfit(x[keep] - 100, e[keep], 3)
    g.curve(lambda u: float(np.polyval(fit, u - 100)), color=HF, width=1.8)
    p, q = g(98, at[98][1]), g(102, at[102][1])
    slope = (at[102][1] - at[98][1]) / (4 / BOHR)
    assert round(slope, 4) == 0.0523 and round(at[100][2], 4) == 0.0527
    d = (q - p) / np.linalg.norm(q - p)
    c.segment(p - 0.8 * d, q + 0.8 * d, color=BAD, width=1.4)
    c.path([p, (q[0], p[1]), q], color=BAD, width=0.9, dash="dashed")
    computed(c, p, HF)
    computed(c, q, HF)
    lines(c, (p[0] + q[0]) / 2, p[1] - 0.32, "4 pm = 0.0756 bohr", size="footnotesize")
    c.text((q[0] - 0.1, p[1] + 0.35), STRUT + "0.00395", pos="left", gap=0, size="footnotesize")
    lines(c, 10.1, 6.35, "slope 0.0523 $E_\\mathrm{h}$/bohr", color=BAD)
    lines(c, 10.65, 0.8, "98 pm to 102 pm, enlarged", color="muted")
