"""F4, Chapter 9, fig:grp-problem-models. Two molecules with full balls."""

from _f4_groups import has, page, spheres

from chb.figlib import FULL, elements, figure, molecules

COLOURS = "real"
PAIR = (
    (3.7, has(molecules.structure("structures/ethyl-propanoate.yaml"), "ester"), 0, 0, "a"),
    (10.4, has(molecules.structure("structures/n-methylethanamide.yaml"), "amide"), 0, 0, "b"),
)


@figure("f4-09-problem-spheres", size=(FULL, 2.1), aspect="auto", kind="molecule-3d",
        alt="Two flat molecules as models with full balls. In a, five dark carbons and two red oxygens: a chain of three "
            "carbons, an oxygen on the third, a second oxygen between it and two more carbons. In b, three carbons, one red "
            "oxygen and one blue nitrogen: a chain of two carbons, an oxygen on the second, then the nitrogen with one "
            "hydrogen and a last carbon. Under them a legend for the four colours.")
def problem_spheres(c):
    page(c, FULL, 2.1)
    for x, mol, turn, tilt, letter in PAIR:
        spheres(c, mol, (x, 3.15), 0.5, turn, tilt)
        c.text((x - 2.9, 4.85), rf"\strut \textbf{{{letter}}}", color="mutedtext")
    for k, (sym, name) in enumerate((("C", "carbon"), ("H", "hydrogen"), ("O", "oxygen"), ("N", "nitrogen"))):
        x = 2.0 + 2.7 * k
        c.circle((x, 0.45), 0.2, n=60, fill=elements.colour(sym), color="#1E293B", width=0.6)
        c.text((x + 0.35, 0.45), rf"\strut {name}", pos="right", gap=0)
