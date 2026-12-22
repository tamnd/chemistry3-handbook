"""F4, Chapter 5, fig:ske-problem-spheres. A flat molecule with full balls, to be drawn as lines."""

from _f4_skel import page, spheres

from chb.figlib import WIDE, elements, figure, molecules

COLOURS = "real"
MOL = molecules.structure("structures/cinnamaldehyde.yaml")
assert MOL.formula == "C9H8O"


@figure("f4-05-problem-spheres-to-lines", size=(WIDE, 2.0), aspect="auto", kind="molecule-3d",
        alt="A flat molecule as a model with full balls: nine dark carbons, eight white hydrogens and one red oxygen. Six of the carbons form a "
            "ring with five hydrogens. The other three form a chain that ends at the oxygen, and each of them has one hydrogen.")
def problem_spheres_to_lines(c):
    page(c, WIDE, 2.0)
    spheres(c, MOL, (4.3, 2.55), scale=0.62)
    for k, (sym, name) in enumerate((("C", "carbon"), ("H", "hydrogen"), ("O", "oxygen"))):
        y = 3.6 - 0.95 * k
        c.circle((8.6, y), 0.25, n=60, fill=elements.colour(sym), color="#1E293B", width=0.6)
        c.text((9.05, y), r"\strut " + name, pos="right", gap=0)
