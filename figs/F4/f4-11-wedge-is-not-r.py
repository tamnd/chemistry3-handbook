"""F4, Chapter 11, fig:han-wedges-abc. Three wedge drawings of lactic acid: the kind of wedge does not tell the letter."""

from _f4_11 import centre, drawn, page

from chb.figlib import WIDE, figure

COLOURS = "real"
THREE = {"A": ({"CH3": (210, "-"), "COOH": (330, "-"), "OH": (115, "w"), "H": (65, "h")}, "R"),
         "B": ({"COOH": (210, "-"), "CH3": (330, "-"), "OH": (65, "h"), "H": (115, "w")}, "R"),
         "C": ({"COOH": (210, "-"), "CH3": (330, "-"), "OH": (115, "w"), "H": (65, "h")}, "S")}


@figure("f4-11-wedge-is-not-r", size=(WIDE, 1.45), aspect="auto", kind="structure",
        alt="Three wedge drawings of lactic acid. A has CH3 at the left, COOH at the right, OH on a full wedge and H on a broken one. B has COOH at "
            "the left, CH3 at the right, OH on a broken wedge and H on a full one. C has COOH at the left, CH3 at the right, OH on a full wedge "
            "and H on a broken one.")
def wedge_is_not_r(c):
    page(c, WIDE, 1.45)
    for k, (name, (g, want)) in enumerate(THREE.items()):
        x = 2.54 * WIDE * (2 * k + 1) / 6
        assert drawn(g) == want, (name, drawn(g))
        centre(c, (x, 1.75), g, size=0.95, ranks=False)
        c.text((x, 0.35), rf"\textbf{{{name}}}")
