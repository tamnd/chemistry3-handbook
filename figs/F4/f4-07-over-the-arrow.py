"""F4, Chapter 7, fig:arr-over-the-arrow. What stands over an arrow: light, heat, a solvent, a catalyst."""

from _f4_tags import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

H = 1.75
S = r"\mathrm{%s}"
ROWS = [("light", r"\mathrm{Cl_2}", r"h\nu", r"2\,\mathrm{Cl}", ({"Cl2": 1}, {"Cl": 2})),
        ("heat", r"\mathrm{CaCO_3}", r"\Delta", r"\mathrm{CaO} + \mathrm{CO_2}", ({"CaCO3": 1}, {"CaO": 1, "CO2": 1})),
        ("a solvent", r"\mathrm{NaCl(s)}", r"\mathrm{H_2O}", r"\mathrm{Na^+(aq)} + \mathrm{Cl^-(aq)}", ({"NaCl": 1}, {"Na+": 1, "Cl-": 1})),
        ("a catalyst", r"2\,\mathrm{H_2O_2}", "catalase", r"2\,\mathrm{H_2O} + \mathrm{O_2}", ({"H2O2": 2}, {"H2O": 2, "O2": 1}))]


@figure("f4-07-over-the-arrow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four equations with a note over the arrow. Light: Cl2 gives 2 Cl, with h nu. Heat: CaCO3 gives CaO and CO2, with a "
            "triangle. A solvent: solid NaCl gives Na+ and Cl- in water, with H2O. A catalyst: 2 H2O2 give 2 H2O and O2, with "
            "the word catalase.")
def over_the_arrow(c):
    page(c, FULL, H)
    for i, (words, left, note, right, (a, b)) in enumerate(ROWS):
        ch.conserved(a, b)
        x, y = 0.1 + 6.35 * (i % 2), 2.95 - 2.2 * (i // 2)
        c.text((x, y + 0.85), words, pos="right", gap=0, color="accent")
        c.label((x + 1.45, y), left, pos="left", gap=0)
        c.path([(x + 1.6, y), (x + 2.95, y)], width=0.8, arrow="->")
        c.label((x + 2.25, y + 0.27), note if note.startswith("\\") or note.startswith("h") else r"\mathrm{%s}" % note, pos="center")
        c.label((x + 3.1, y), right, pos="right", gap=0)
