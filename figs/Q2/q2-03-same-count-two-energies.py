"""Q2, Chapter 3, fig:bas-same-count. HF energies of water in sets with the same number of functions. Data: data/Q2/water-ladder, ladder.csv."""
from _q2_03 import FULL, HF, HYBRID, KJ, SET, STRUT, bar, figure, frame, ladder, page


@figure("q2-03-same-count-two-energies", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Five horizontal bars: how far the HF energy of water lies above that in cc-pV5Z. With 13 functions: 3-21G 1264.5 kJ/mol, 6-31G 218.1. With 24 functions: def2-SVP 278.5, 6-31G** 116.7, cc-pVDZ 105.7.")
def same(c):
    page(c, FULL, 2.3)
    l = ladder()
    f = frame(c, (0, 1400), (0, 6), (4.3, 1.1, 13.0, 5.6))
    f.axes("", "", grid=False, xticks=[0, 200, 400, 600, 800, 1000, 1200], yticks=[])
    for s, y, col in (("3-21g", 5.2, HF), ("6-31g", 4.3, HF), ("def2-svp", 2.8, HYBRID), ("6-31g**", 1.9, HYBRID), ("cc-pvdz", 1.0, HYBRID)):
        v = (l[s][1] - l["cc-pv5z"][1]) * KJ
        a, b = f(0, y - 0.32), f(v, y + 0.32)
        bar(c, *a, *b, color=col)
        c.text(f(v, y), STRUT + f"{v:.1f}", pos="right", gap=3)
        c.text((4.2, f(0, y)[1]), STRUT + SET[s], pos="left", gap=0)
        assert l[s][0] == (13 if col == HF else 24)
    for y, w in ((4.75, "13 functions"), (1.9, "24 functions")):
        c.text((0.1, f(0, y)[1]), STRUT + w, pos="right", gap=0, color="muted")
    c.text((8.65, 0.25), STRUT + "above the energy in cc-pV5Z, kJ/mol")
