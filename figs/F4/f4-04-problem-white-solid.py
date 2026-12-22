"""F4, Chapter 4, fig:cpx-problem-white. Silver chloride from a salt CrCl3*6H2O with one, two or three free chlorides, computed."""

from _f4_tags import COUNT, MARK

from chb.figlib import WIDE, figure

SALT = 51.996 + 3 * 35.45 + 6 * (2 * 1.008 + 15.999)      # g/mol
AGCL = 107.868 + 35.45
SLOPE = [n * AGCL / SALT for n in (1, 2, 3)]
assert abs(SALT - 266.436) < 1e-3 and [round(0.5 * s, 3) for s in SLOPE] == [0.269, 0.538, 0.807]


@figure("f4-04-problem-white-solid", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Mass of silver chloride in g against the mass of the salt in g, from 0 to 0.5. Three straight lines A, B and C start at "
            "zero. At 0.500 g of the salt A is at 0.269 g, B at 0.538 g and C at 0.807 g.")
def problem_white_solid(c):
    c.view(-0.075, 0.655, -0.17, 1.0)
    for x in (0.1, 0.2, 0.3, 0.4, 0.5):
        c.segment((x, 0), (x, 0.9), color="light", width=0.6)
    for y in (0.2, 0.4, 0.6, 0.8):
        c.segment((0, y), (0.5, y), color="light", width=0.6)
    c.axes(0, 0.5, 0, 0.9, xlabel=r"\text{salt in g}", ylabel=r"\text{silver chloride in g}", xticks=(0.1, 0.2, 0.3, 0.4, 0.5),
           yticks=(0, 0.2, 0.4, 0.6, 0.8), origin=(0, 0), over=0.04)
    for name, s in zip("ABC", SLOPE):
        c.segment((0, 0), (0.5, 0.5 * s), color=MARK, width=1.6)
        c.point((0.5, 0.5 * s), color=MARK, r=1.8)
        c.text((0.512, 0.5 * s), rf"\textbf{{{name}}}", pos="right", gap=0, color=MARK)
        c.text((0.545, 0.5 * s), f"{0.5 * s:.3f} g", pos="right", gap=0, color=COUNT)
