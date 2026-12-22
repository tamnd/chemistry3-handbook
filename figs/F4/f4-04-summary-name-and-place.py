"""F4, Chapter 4, fig:cpx-summary. Four questions to the green ion, and the part of the formula or of the name that answers."""

from _f4_complex import HUE, octahedron, page, tint
from _f4_tags import COUNT, MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("the bracket", MARK, "Who stays together?", r"$\mathrm{[CoCl_2(NH_3)_4]^+}$", "silver and current"),
        ("the ligands", HUE["NH3"], "Which partners, and how many?", "tetraamminedichlorido", "the order of the letters"),
        ("the numeral", HUE["CN"], "What has the metal given?", "cobalt(III)", "a sum of charges"),
        ("the place", COUNT, "Who is across from whom?", r"\textit{trans}-", "the angle at the metal"))


@figure("f4-04-summary-name-and-place", size=(FULL, 3.0), aspect="auto", kind="map",
        alt="On the left the green ion, cobalt with four ammonias in the belt and a chlorine above and below. On the right four boxes. "
            "The bracket answers who stays together, found with silver and current. The ligands answer which partners and how many, in "
            "the order of the letters. The numeral answers what the metal has given, by a sum of charges. The place answers who is "
            "across from whom, by the angle at the metal.")
def summary_name_and_place(c):
    page(c, FULL, 3.0)
    n, l = "NH3", "Cl"
    octahedron(c, 1.75, 4.1, "Co", (l, l, n, n, n, n), s=1.35, r=0.4, m=0.35)
    c.text((1.75, 1.75), STRUT + "the green ion", color="muted")
    for k, (name, hue, asks, says, how) in enumerate(ROWS):
        y = 5.85 - 1.86 * k
        c.rounded_rect(3.75, y - 0.02, 13.4, y + 1.6, 0.12, fill=tint(hue, 0.93), color=hue, width=1.0)
        c.text((3.98, y + 1.17), rf"{STRUT}\textbf{{{name}}}", pos="right", gap=0, color=hue)
        c.text((13.15, y + 1.17), STRUT + asks, pos="left", gap=0)
        c.text((3.98, y + 0.42), STRUT + says, pos="right", gap=0)
        c.text((13.15, y + 0.42), STRUT + how, pos="left", gap=0, color="muted")
