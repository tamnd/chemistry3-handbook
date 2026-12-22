"""F2, Where a hazard line comes from, fig:f2-four-records. Acetone in four records, and what each of them speaks about.

The entry of the common list is in substances/ and in data/F2/ghs-registry. The lines of the card are, shortened, those of the International Chemical Safety Card
as the page of PubChem for compound 180 shows them. The label and the sheet are drawings of this book."""

from _f2_label import MARK, card, left, pictures

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-00-four-records", size=(FULL, 3.35), kind="drawing",
        alt="Four pieces of paper about acetone. A label with two pictures, the word Danger and three sentences: it speaks about this bottle. A data sheet with "
            "sections 1, 8 and 9: about this product. A line of the common list of the European Union with codes: about the pure substance. A card "
            "of ILO and WHO with short lines: about the pure substance, for people who work with it.")
def records(c):
    c.view(0, 13.4, 0, 8.5)
    boxes = [(0.1, 4.75, "1  the label", "speaks about this bottle"), (6.9, 4.75, "2  the data sheet", "speaks about this product"),
             (0.1, 0.4, "3  the common list", "speaks about the pure substance"), (6.9, 0.4, "4  the card of ILO and WHO", "speaks to the person who works with it")]
    for x, y, name, about in boxes:
        card(c, x, y, x + 6.4, y + 2.75)
        c.text((x, y + 3.35), name, pos="right", gap=0)
        left(c, x, y + 2.98, about, color=MARK)
    left(c, 0.3, 7.15, "Acetone", size="normalsize")
    pictures(c, 0.3, 6.15, 0.55, ["GHS02", "GHS07"])
    left(c, 2.95, 7.15, "Danger", size="normalsize")
    left(c, 2.95, 6.6, ["Highly flammable", "liquid and vapour.", "Causes serious", "eye irritation. ..."], step=0.42)
    left(c, 7.1, 7.15, ["1   name, maker, date, number to call", "8   gloves: material, and time", r"9   flash point: $-18\,^\circ$C, closed cup", "16  what was changed, and when"], step=0.62)
    left(c, 0.3, 2.8, ["606-001-00-8   acetone   67-64-1", "GHS02, GHS07, Dgr", "H225, H319, H336", "EUH066"], step=0.62)
    left(c, 7.1, 2.8, [r"flash point $-18\,^\circ$C", "distant ignition possible", "attacks plastics", "gloves, safety glasses"], step=0.62)
