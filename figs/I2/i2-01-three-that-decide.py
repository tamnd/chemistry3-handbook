"""I2, Chapter 1, fig:wer-decide. The twelve salts of the paper as letters on one axis, with the ruler of known salts."""

from _i2_01 import needle_axis, page, readings, value

from chb.figlib import FULL, figure

COLOURS = "real"


def twelve():
    start = readings()[1]
    first = {"F": "Platiniamminchlorid", "I": "Platosemidiamminchlorid", "J": "Bromopraseokobaltbromid"}
    mean = {"A": ("Chlorid der Base von Drechsel", 1000), "B": ("Xanthokobaltbromid", 1000), "C": ("Hexaminkobaltnitrit", 500),
            "D": ("Erstes Salz von Cossa", 1000), "E": ("Roseokobaltbromid", 1000), "G": ("Platinidiamminchlorid", 1000),
            "H": ("Erdmannsches Salz", 1000), "K": ("Platodiamminchlorid", 1000), "L": ("Platosamminchlorid", 1000, "after long warming")}
    return {k: value(*v) for k, v in mean.items()} | {k: start[v][0][1] for k, v in first.items()}


@figure("i2-01-three-that-decide", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="An axis of the molar conductivity with twelve letters: I 1.17, F 3.52 and C 7.43 at the far left, L 22.4, H 99.3, D 106.8, J 190.6, "
            "G 228.9, B 236.8, K 260.8, E 412.9 and A 522.9. Below the letters three marks of known salts with two, three and four ions.")
def three_that_decide(c):
    page(c, FULL, 2.1)
    at = needle_axis(c, 0.6, 12.9, 1.15, hi=560)
    data = twelve()
    want = {"A": 522.9, "B": 236.8, "C": 7.43, "D": 106.8, "E": 412.9, "F": 3.52, "G": 228.9, "H": 99.3, "I": 1.17, "J": 190.6, "K": 260.8, "L": 22.4}
    assert all(abs(data[k] - v) < 0.06 for k, v in want.items()), data
    for n, v in ((2, 106.0), (3, 257.6), (4, 426.9)):
        c.polygon([(at(v), 1.2), (at(v) - 0.13, 1.5), (at(v) + 0.13, 1.5)], fill="#15803D", color="#15803D", width=0.4)
        c.text((at(v) + 0.2, 1.55), f"{n} ions", pos="right", gap=0, color="#15803D")
    height = {"I": 4.6, "F": 3.8, "C": 3.0, "L": 2.35, "H": 3.9, "D": 3.0, "G": 3.9, "B": 3.0, "K": 3.0}
    for k, v in data.items():
        y = height.get(k, 3.0)
        c.segment((at(v), 1.15), (at(v), y - 0.3), color="#94A3B8", width=0.8)
        c.circle((at(v), y - 0.3), 0.07, fill="#1D4ED8", color="#1D4ED8", width=0.4)
        near = k in "IFCL"                            # beside its point, because the lines stand close
        c.text((at(v) + (0.15 if near else 0), y - (0.3 if near else 0)), rf"\textbf{{{k}}}", pos="right" if near else "center", gap=0, color="#1D4ED8")
