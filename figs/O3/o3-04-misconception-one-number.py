"""O3, Chapter 4, fig:sup-wrong-one-number. A molecule with one number, crossed out, and the same molecule with three."""

from _o3_04 import DMSO, GAS, GREY, WATER, cross, gas, hook, molecules, number_box, page, pka, put, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o3-04-misconception-one-number", size=(FULL, H), kind="structure",
        alt="Above, crossed out: tert-butanol with the single label acidity 19. Below, with a hook: tert-butanol with three labels, in water 19.2, in DMSO 32.2, in the gas "
            "1568 kJ/mol.")
def numbers(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/2-methylpropan-2-ol.yaml")
    for y in (4.95, 1.65):
        put(c, lambda cc, p: molecules.skeletal(cc, mol, p), 1.7, y)
    c.segment((0.3, 3.35), (13.1, 3.35), color=GREY, width=0.6, dash="dashed")
    cross(c, 0.7, 4.95, 0.22)
    hook(c, 0.7, 1.65, 0.24)
    number_box(c, 6.0, 4.95, 3.0, 0.75, "acidity: 19", GREY)
    words(c, 7.9, 4.95, "Where?", GREY, "right")
    for k, (t, v, ink) in enumerate((("in water", f"{pka('tert-butanol'):.1f}", WATER), ("in DMSO", f"{pka('tert-butanol', 'dmso'):.1f}", DMSO),
                                     ("in the gas", f"{gas('tert-butanol')[0]:.0f} kJ/mol", GAS))):
        number_box(c, 5.75 + 2.95 * k, 1.65, 2.7, 1.3, [t, v], ink)
