"""P1, Chapter 5, fig:lin-bohr-fails-helium. The energy that frees one electron, from the circles of Bohr and measured,
for H, He+ and He. The value of the circles for He is computed in _p1_05.bohr_helium()."""

from _p1_05 import E1, EHE, HE1, bohr_helium

from chb.figlib import WIDE, figure, tint

ROWS = ((r"\mathrm{H}", "1 electron", 13.6, E1), (r"\mathrm{He^{+}}", "1 electron", 54.4, EHE),
        (r"\mathrm{He}", "2 electrons", bohr_helium(), HE1))
assert [round(a - b, 1) for _, _, a, b in ROWS] == [0.0, 0.0, 4.3]


@figure("p1-05-bohr-fails-helium", size=(WIDE, 2.3), kind="graph",
        alt="Pairs of bars. For the hydrogen atom both bars have 13.6 electronvolts, and for the ion He plus both have 54.4. "
            "For the helium atom with two electrons the circles give 28.9 and the measurement gives 24.6.")
def bohr_fails_helium(c):
    k = 0.13
    for i, (name, words, model, true) in enumerate(ROWS):
        y = 3.4 - 1.5 * i
        c.label((-1.75, y + 0.18), name, pos="right", gap=0)
        c.text((-1.75, y - 0.28), words, pos="right", gap=0, size="footnotesize")
        for dy, v, fill, col in ((0.04, model, "white", "ink"), (-0.46, true, tint("accent", 0.35), "accent")):
            c.polygon([(0.5, y + dy), (0.5 + k * v, y + dy), (0.5 + k * v, y + dy + 0.42), (0.5, y + dy + 0.42)],
                      fill=fill, color=col, width=0.8)
            c.text((0.5 + k * v, y + dy + 0.21), f"{v:.1f}", pos="right", gap=4, size="footnotesize")
    for y, fill, col, t in ((1.0, "white", "ink", "circles of Bohr"), (0.45, tint("accent", 0.35), "accent", "measured")):
        c.polygon([(5.7, y), (6.2, y), (6.2, y + 0.32), (5.7, y + 0.32)], fill=fill, color=col, width=0.8)
        c.text((6.3, y + 0.16), t, pos="right", gap=3, size="footnotesize")
    c.text((2.6, -0.25), "energy to free one electron, in eV", pos="below", gap=3, size="footnotesize")
