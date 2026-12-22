"""F4, Chapter 3, fig:sal-wrong-names. Five wrong names, made up by us, each with its reason and the right name."""

from _f4_tags import COUNT, MARK, MINUS, cross, hook, page, tint

from chb.figlib import FULL, figure

ROWS = ((r"\mathrm{Fe_2O_3}", "iron(II) oxide", "II counts the irons", "iron(III) oxide"),
        (r"\mathrm{PbO_2}", "lead(II) oxide", "II counts the oxygens", "lead(IV) oxide"),
        (r"\mathrm{CaCl_2}", "calcium dichloride", "a salt does not count", "calcium chloride"),
        (r"\mathrm{Na_2SO_3}", "sodium sulfate", "three oxygens, not four", "sodium sulfite"),
        (r"\mathrm{N_2O}", "nitrogen oxide", "a molecule must count", "dinitrogen monoxide"))


@figure("f4-03-wrong-numeral-gallery", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A list with five formulas, a wrong name with a cross, the reason, and the right name with a hook. Fe2O3 is not "
            "iron(II) oxide, because the numeral does not count irons; it is iron(III) oxide. PbO2 is lead(IV) oxide. "
            "CaCl2 is calcium chloride and not calcium dichloride. Na2SO3 is sodium sulfite. N2O is dinitrogen monoxide.")
def wrong_numeral_gallery(c):
    page(c, FULL, 2.45)
    top = 5.85
    for x, words in ((1.75, "wrong"), (5.55, "what went wrong"), (9.95, "right")):
        c.text((x, top), r"\strut " + words, pos="right", gap=0, color="muted")
    for k, (tex, wrong, why, right) in enumerate(ROWS):
        y = 5.05 - 1.05 * k
        c.label((0.1, y), tex, pos="right", gap=0)
        cross(c, 1.95, y, 0.11)
        c.text((2.2, y), r"\strut " + wrong, pos="right", gap=0, color=MINUS)
        c.rounded_rect(5.5, y - 0.33, 9.3, y + 0.33, 0.08, fill=tint(COUNT, 0.86), color=COUNT, width=0.7)
        c.text((7.4, y), r"\strut " + why)
        hook(c, 9.8, y, 0.14)
        c.text((10.1, y), r"\strut " + right, pos="right", gap=0, color=MARK)
