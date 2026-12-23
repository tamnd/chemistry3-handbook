"""P4, Chapter 8, fig:pas-tied. Three hundred invented copies of the table of 1921: the enthalpy and the entropy of each."""

from _p4_08 import FULL, GAS, INK, PASS, SMALL, WAY, Eyring, constant, frame, np, page, rings, text

from chb.figlib import figure

W, H = 0.9 * FULL, 3.0
SEED, NOISE, N = 1921, 0.04, 300


def copies():
    rng, true, out = np.random.default_rng(SEED), np.array([constant(GAS.dh - t * GAS.ds / 1e3, t) for t in GAS.t]), []
    for _ in range(N):
        q = Eyring(GAS.t, true * np.exp(NOISE * rng.standard_normal(5)))
        out.append((q.ds, q.dh))
    return np.array(out)


C = copies()
TM = 1 / GAS.xm
assert round(TM, 1) == 317.5 and abs(np.polyfit(C[:, 0], C[:, 1], 1)[0] * 1e3 - TM) < 2 and np.corrcoef(C.T)[0, 1] > 0.998


@figure("p4-08-enthalpy-and-entropy-tied", size=(W, H), kind="graph",
        alt="Three hundred open rings, with the entropy from minus 5 to 20 on the lower axis and the enthalpy from 97 to 105 kilojoules per mole on the other. All of them lie close to one "
            "rising straight line with the slope 317.5 kelvin.")
def tied(c):
    page(c, W, H)
    f = frame(c, (-5, 21), (96.5, 105.5), (1.1, 0.95, 9.4, 6.6))
    f.axes(r"\Delta S^\ddagger", r"\Delta H^\ddagger", r"\mathrm{J/(K\,mol)}", r"\mathrm{kJ/mol}", xticks=(-5, 0, 5, 10, 15, 20), yticks=range(97, 106, 2), over=0.2)
    assert C[:, 0].min() > -5 and C[:, 0].max() < 21 and C[:, 1].min() > 96.5 and C[:, 1].max() < 105.5
    rings(c, f, C[:, 0], C[:, 1], PASS, 1.3)
    f.curve(lambda s: GAS.dh + TM * (s - GAS.ds) / 1e3, -4.6, 20.4, color=WAY, width=1.0)
    text(c, *f(3.2, 103.6), "slope of the line: 317.5 K", WAY, "above", gap=0)
    text(c, *f(12.0, 98.3), "one ring: one invented copy", PASS, "above", gap=0, size=SMALL)
