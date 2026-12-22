"""F4, Chapter 9, fig:grp-three-ohs. Sodium hydroxide, ethanol and ethanoic acid in water."""

from _f4_groups import KINDS, MINUS, PLUS, glow, has, page, skeleton
from _f4_tags import STRUT, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import BACK

ETHANOL = has(molecules.structure("structures/ethanol.yaml"), "alcohol")
ACID = has(molecules.structure("structures/ethanoic-acid.yaml"), "acid")
ION = has(molecules.structure("structures/ethanoate.yaml"), "salt")
COLUMNS = (("sodium hydroxide", "two ions, and OH$^-$ is free", "basic", PLUS),
           ("ethanol", "the OH stays on its carbon", "neither sour nor basic", "#475569"),
           ("ethanoic acid", "some of the H leave", "sour", MINUS))


@figure("f4-09-three-ohs", size=(FULL, 2.85), aspect="auto", kind="structure",
        alt="Three columns. Sodium hydroxide: in water the ions Na+ and OH- are apart, and the solution is basic. Ethanol: "
            "the OH stays on its carbon, and the solution is neither basic nor sour. Ethanoic acid: the H of the OH leaves as "
            "H+, the rest keeps a minus charge, and the solution is sour.")
def three_ohs(c):
    page(c, FULL, 2.85)
    for k, (name, what, result, colour) in enumerate(COLUMNS):
        x = 2.3 + 4.43 * k
        c.rounded_rect(x - 2.1, 0.1, x + 2.1, 7.14, 0.14, color="muted", width=0.8)
        c.text((x, 6.8), rf"\strut \textbf{{{name}}}")
        c.rounded_rect(x - 1.95, 2.05, x + 1.95, 3.8, 0.1, color=None, fill=tint(PLUS, 0.9), layer=BACK)
        c.arrow((x, 4.6), (x, 3.95), color="muted", width=1.0)
        c.text((x + 0.2, 4.27), STRUT + "in water", size="footnotesize", color="mutedtext", pos="right")
        c.text((x, 1.68), STRUT + what, size="footnotesize")
        c.rounded_rect(x - 1.95, 0.3, x + 1.95, 1.15, 0.1, color=colour, width=1.0, fill=tint(colour, 0.84))
        c.text((x, 0.72), rf"\strut \textbf{{{result}}}", color=colour)
    c.text((2.3, 5.45), r"\mathrm{NaOH}", math=True)
    c.text((1.35, 2.92), r"\mathrm{Na^+}", math=True)
    c.text((3.25, 2.92), r"\mathrm{OH^-}", math=True, color=MINUS)
    for y in (5.45, 2.92):
        d = skeleton(c, ETHANOL, (6.73, y), 0.8)
        glow(c, d, [3], KINDS["alcohol"].colour, 0.24)
    d = skeleton(c, ACID, (11.16, 5.45), 0.75)
    glow(c, d, [2, 3, 4], KINDS["acid"].colour, 0.22)
    d = skeleton(c, ION, (10.6, 2.92), 0.75)
    c.text((12.5, 2.92), r"\mathrm{H^+}", math=True, color=PLUS)
