"""I2, Chapter 4, fig:cfs-turned-over. Octahedron and tetrahedron with the same charges at the same distance, on one scale."""

from _i2_04 import AIMS, BETWEEN, FOUR, SIX, energies, page, stair

from chb.figlib import FULL, figure


@figure("i2-04-tetrahedron-turns-it-over", size=(FULL, 2.35), aspect="auto", kind="energy-profile",
        alt="Two columns of levels on one scale. Octahedron: two levels at plus 0.60 and three at minus 0.40. Tetrahedron: three levels at plus "
            "0.18 and two at minus 0.27. The gap of the tetrahedron is four ninths of the other one.")
def tetrahedron_turns_it_over(c):
    page(c, FULL, 2.35)
    six, four = energies(SIX), energies(FOUR)
    assert abs((four["xy"] - four["z2"]) / (six["z2"] - six["xy"]) - 4 / 9) < 1e-9
    y, k = 2.8, 3.6
    c.segment((1.6, y), (11.5, y), color="muted", width=0.8, dash="dashed")
    c.text((1.45, y), "mean", pos="left", gap=0, color="muted")
    stair(c, 4.0, y, k, [(six["z2"], 2, AIMS, rf"$+{six['z2']:.2f}$"), (six["xy"], 3, BETWEEN, rf"$-{-six['xy']:.2f}$")])
    stair(c, 9.4, y, k, [(four["xy"], 3, AIMS, rf"$+{four['xy']:.2f}$"), (four["z2"], 2, BETWEEN, rf"$-{-four['z2']:.2f}$")])
    c.label((2.9, y + 0.6 * k), r"\mathrm{e_g}", pos="left", gap=0, color=AIMS)
    c.label((2.9, y - 0.4 * k), r"\mathrm{t_{2g}}", pos="left", gap=0, color=BETWEEN)
    c.label((8.3, y + four["xy"] * k), r"\mathrm{t_2}", pos="left", gap=0, color=AIMS)
    c.label((8.3, y + four["z2"] * k), r"\mathrm{e}", pos="left", gap=0, color=BETWEEN)
    for x, a, b, words in ((6.5, six["xy"], six["z2"], r"\Delta_\mathrm{o}"), (11.9, four["z2"], four["xy"], r"\Delta_\mathrm{t} = \frac{4}{9}\Delta_\mathrm{o}")):
        c.arrow((x, y + k * (a + b) / 2), (x, y + k * b), width=0.9)
        c.arrow((x, y + k * (a + b) / 2), (x, y + k * a), width=0.9)
        c.label((x + 0.12, y + k * (a + b) / 2), words, pos="right", gap=0)
    c.text((4.0, 0.45), r"\strut octahedron", gap=0)
    c.text((9.4, 0.45), r"\strut tetrahedron", gap=0)
