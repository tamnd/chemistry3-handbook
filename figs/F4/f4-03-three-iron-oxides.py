"""F4, Chapter 3, fig:sal-three-iron-oxides. Photographs of three powders of iron and oxygen."""

from _f4_tags import page

from chb.figlib import FULL, figure, photo


@figure("f4-03-three-iron-oxides", size=(FULL, 1.8), aspect="auto", kind="photograph",
        alt="Three photographs of powders. Iron(III) oxide, two irons for three oxygens, is dark red. The oxide with "
            "three irons for four oxygens is black, on a watch glass. Iron(II) oxide, one to one, is black too.")
def three_iron_oxides(c):
    page(c, FULL, 1.8)
    for i, (name, tex) in enumerate((("iron-iii-oxide", r"\mathrm{Fe_2O_3}"), ("iron-ii-iii-oxide", r"\mathrm{Fe_3O_4}"),
                                     ("iron-ii-oxide", r"\mathrm{FeO}"))):
        x = 0.1 + 4.5 * i
        picture = photo.read(f"photos/{name}")
        photo.show(c, picture, 4.25, at=(x, 4.0), credit=False)
        c.text((x, 0.78), f"Photograph: {picture.record['author']},", pos="right", gap=0, color="muted")
        c.text((x, 0.35), picture.record["licence"], pos="right", gap=0, color="muted")
        c.label((x + 2.125, 4.32), tex, pos="center")
