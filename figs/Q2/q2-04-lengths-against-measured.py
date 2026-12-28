"""Q2, Chapter 4, fig:min-lengths. Computed minus measured length of eight bonds, for Hartree-Fock and B3LYP."""
from _q2_04 import FULL, HF, HYBRID, STRUT, computed, figure, frame, lines, num, page, rows

MEASURED = {"H2": 74.144, "N2": 109.77, "O2": 120.75, "CO": 112.83, "HCl": 127.46, "CO2": 116.2, "CH4": 108.7, "H2O": 95.8}   # pm, as the table of the text
NAMES = {"H2": "H$_2$", "N2": "N$_2$", "O2": "O$_2$", "CO": "CO", "HCl": "HCl", "CO2": "CO$_2$", "CH4": "CH$_4$", "H2O": "H$_2$O"}


@figure("q2-04-lengths-against-measured", size=(FULL, 3.0), kind="graph",
        alt="Eight rows, one for each bond, with a line at zero. The grey circles of Hartree-Fock all lie to the left, between 0.4 and 3.2 pm, and O2 the farthest with 5.6 pm. The blue circles of B3LYP all lie within 0.8 pm of zero, on both sides.")
def chart(c):
    page(c, FULL, 3.0)
    data = {r["molecule"]: (float(r["hf_pm"]), float(r["b3lyp_pm"])) for r in rows("Q2", "walks", "extract", "lengths.csv")}
    f = frame(c, (-6, 1.4), (0, 8), (1.8, 1.2, 12.9, 6.8))
    f.axes("", "", xticks=(-6, -5, -4, -3, -2, -1, 0, 1), yticks=(), grid=True, over=0)
    c.segment(f(0, 0), f(0, 8), color="ink", width=1.2)
    lines(c, 7.35, 0.42, "computed minus measured length, pm")
    miss = {k: [round(v - m, 1) for v in data[k]] for k, m in MEASURED.items()}
    assert all(-3.2 <= a <= -0.4 for k, (a, _) in miss.items() if k != "O2") and miss["O2"][0] == -5.6 and all(abs(b) < 0.8 for _, b in miss.values()), miss
    for i, (name, m) in enumerate(MEASURED.items()):
        y = 7.5 - i
        c.text((0.3, f(0, y)[1]), STRUT + NAMES[name], pos="right", gap=0)
        c.segment(f(-6, y), f(1.4, y), color="light", width=0.6)
        for v, color in zip(data[name], (HF, HYBRID), strict=True):
            c.segment(f(0, y), f(v - m, y), color=color, width=2.2)
            computed(c, f(v - m, y), color)
    c.text((2.0, 7.15), STRUT + "Hartree-Fock", pos="right", gap=0, color=HF)
    c.text((5.0, 7.15), STRUT + "B3LYP", pos="right", gap=0, color=HYBRID)
