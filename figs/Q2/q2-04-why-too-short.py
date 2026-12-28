"""Q2, Chapter 4, fig:min-too-short. Two curves of the hydrogen molecule, each drawn from its own lowest point."""
from _q2_04 import BOHR, FULL, HF, KJ, STRUT, WAVE, figure, frame, lines, np, page, rows


@figure("q2-04-why-too-short", size=(FULL, 3.0), kind="graph",
        alt="A graph of the energy above the lowest point against the distance of two hydrogen atoms from 50 to 200 pm. Both curves nearly agree on the left wall. On the right the curve of one determinant rises faster and is 150 kJ/mol higher at 200 pm. A small window shows the two lowest points, 73.4 and 74.3 pm.")
def chart(c):
    page(c, FULL, 3.0)
    data = rows("Q1", "bonds-hf", "extract", "h2-curve.csv")
    r = np.array([float(d["R_bohr"]) for d in data])
    f = frame(c, (45, 205), (0, 520), (1.6, 1.2, 12.9, 7.0))
    f.axes("", "", xticks=(50, 75, 100, 125, 150, 175, 200), yticks=(0, 100, 200, 300, 400, 500), grid=True, over=0)
    lines(c, 7.25, 0.42, "distance of the nuclei, pm")
    c.text((1.75, 7.2), STRUT + "energy above the own lowest point, kJ/mol", pos="right", gap=0)
    g = frame(c, (68, 80), (0, 2.2), (3.9, 4.75, 7.1, 6.45))
    c.polygon([(3.65, 4.0), (7.3, 4.0), (7.3, 6.6), (3.65, 6.6)], color="light", fill="white", width=0.8)
    ends = []
    for key, color, words, at in (("E_one", HF, "one determinant", (164, 455)), ("E_all", WAVE, "exact in this set", (165, 262))):
        e = np.array([float(d[key]) for d in data])
        near = np.polyfit(r[:6] - 1.4, e[:6], 5)
        x = np.linspace(1.2, 1.6, 4001)
        y = np.polyval(near, x - 1.4)
        r0, e0 = x[y.argmin()], y.min()
        ends.append(r0 * BOHR)
        fit = np.polyfit(r[:16] - 2.4, e[:16], 11)
        assert np.abs(np.polyval(fit, r[:16] - 2.4) - e[:16]).max() < 2e-5
        s = np.linspace(1.0, 200 / BOHR, 160)
        c.path([f(q * BOHR, max(0, v)) for q, v in zip(s, KJ * (np.polyval(fit, s - 2.4) - e0), strict=True) if v < 515], color=color, width=1.9)
        c.text(f(*at), STRUT + words, pos="left" if key == "E_one" else "right", gap=0, color=color, halo=True)
        s = np.linspace(68.5, 79.5, 60)
        h = KJ * (np.polyval(near, s / BOHR - 1.4) - e0)
        c.path([g(q, v) for q, v in zip(s, h, strict=True) if v < 2.2], color=color, width=1.6)
        c.segment(g(r0 * BOHR, 0), g(r0 * BOHR, 0) - (0, 0.18), color=color, width=1.2)
        c.text(g(r0 * BOHR, 0) + (-0.12 if key == "E_one" else 0.12, -0.36), STRUT + f"{r0 * BOHR:.1f}", pos="left" if key == "E_one" else "right", gap=0, color=color, size="footnotesize")
    c.segment((3.9, 4.75), (7.1, 4.75), color="muted", width=0.7)
    assert [round(v, 1) for v in ends] == [73.4, 74.3]
