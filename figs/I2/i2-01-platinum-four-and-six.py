"""I2, Chapter 1, fig:wer-platinum. Platinum with four neighbours and with six, from two crystals."""

from _i2_01 import model, page, panel

from chb.figlib import FULL, figure

COLOURS = "real"
FLAT = [(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1)]
CASES = ((FLAT, 230.8, r"$\mathrm{[PtCl_4]^{2-}}$", "four neighbours", 3.4), (FLAT + [(0, 1, 0), (0, -1, 0)], 231.3, r"$\mathrm{[PtCl_6]^{2-}}$",
                                                                       "six neighbours", 10.05))


@figure("i2-01-platinum-four-and-six", size=(FULL, 2.5), aspect="auto", kind="molecule-3d",
        alt="Left, a platinum with four chlorine atoms in one flat ring, each at 230.8 pm, and the places above and below are empty. Right, a "
            "platinum with six chlorine atoms, four in the ring and one above and one below, each at 231.3 pm.")
def platinum_four_and_six(c):
    page(c, FULL, 2.5)
    for ways, d, formula, words, x in CASES:
        panel(c, x - 3.25, 0.1, x + 3.25, 6.2)
        o = (x - 0.75, 3.05)
        model(c, o, "Pt", [("Cl", tuple(d * u for u in p)) for p in ways], 28, 22, 0.0083, "#15803D", rm=0.4, r=0.36)
        if len(ways) == 4:
            for s in (1.65, -1.65):
                c.circle((o[0], o[1] + s), 0.3, fill=None, color="#94A3B8", width=1.0, dash="dashed")
        c.text((x + 2.2, 4.1), formula, gap=0)
        c.text((x + 2.2, 3.1), rf"{d} pm", gap=0, color="#15803D")
        c.text((x + 2.2, 2.55), "each", gap=0, color="#15803D")
        c.text((x - 3.0, 5.8), words, pos="right", gap=0, color="muted")
