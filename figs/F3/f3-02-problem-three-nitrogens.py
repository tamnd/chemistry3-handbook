"""F3, Chapter 2, fig:usi-problem-three-nitrogens. The share of the nitrogen in the mass of ammonium, nitrite and nitrate."""

from _f3_02 import CE, GOOD, MOLAR, POINT, tint

from chb.figlib import WIDE, figure

N = MOLAR["N"]
IONS = (("ammonium", r"\mathrm{NH_4^{+}}", N + 4 * 1.008), ("nitrite", r"\mathrm{NO_2^{-}}", N + 2 * 15.999), ("nitrate", CE["NO3"], N + 3 * 15.999))
assert [f"{100 * N / m:.1f}" for *_, m in IONS] == ["77.6", "30.4", "22.6"]
assert f"{0.5 * N / IONS[0][2] + 0.1 * N / IONS[1][2] + 10 * N / IONS[2][2]:.2f}" == "2.68"


@figure("f3-02-problem-three-nitrogens", size=(WIDE, 1.7), kind="graph",
        alt="Three bars whose length is the molar mass of an ion. Ammonium 18.04, nitrite 46.01, nitrate 62.00 grams for a mole. The first piece of each bar, "
            "14.01 grams, is the nitrogen and has the same length in all three.")
def three_nitrogens(c):
    u = 0.25
    for k, (name, ion, m) in enumerate(IONS):
        y = -1.7 * k
        c.polygon([(0, y - 0.5), (N * u, y - 0.5), (N * u, y + 0.5), (0, y + 0.5)], color=POINT, width=0.9, fill=tint(POINT, 0.55))
        c.polygon([(N * u, y - 0.5), (m * u, y - 0.5), (m * u, y + 0.5), (N * u, y + 0.5)], color=GOOD, width=0.9, fill=tint(GOOD, 0.75))
        c.text((-2.4, y), name, pos="left", gap=0)
        c.label((-1.2, y), ion, pos="center")
        c.text((m * u + 0.25, y), f"{m:.2f} g/mol", pos="right", gap=0)
    c.text((N * u / 2, 1.0), "nitrogen, 14.01", pos="center", color=POINT)
    c.text((40 * u, -1.7 * 2 + 0.0), "oxygen", pos="center", color=GOOD)
