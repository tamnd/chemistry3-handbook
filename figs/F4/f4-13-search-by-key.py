"""F4, Chapter 13, fig:wor-search. From a word in a language that you do not read to the drawing."""

from _f4_skel import skeleton
from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-13-search-by-key", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four boxes in a row with arrows. First a packet with the Finnish word natriumvetykarbonaatti. Second, a record with the CAS "
            "number 144-55-8 and the first letters of a key. Third, the key UIIMBOGNXHQVGW-UHFFFAOYSA-M. Fourth, the drawing: a sodium "
            "ion and a hydrogencarbonate ion.")
def search_by_key(c):
    page(c, FULL, 1.75)
    c.fixed = 1.0
    boxes = ((0.05, 2.5, "the word"), (3.1, 2.5, "the record"), (6.15, 3.55, "the key"), (10.25, 3.1, "the drawing"))
    for k, (x, w, head) in enumerate(boxes):
        c.rounded_rect(x, 0.35, x + w, 3.55, 0.12, fill="white", color=MARK if k else COUNT, width=0.9)
        c.text((x + w / 2, 3.95), STRUT + rf"\textbf{{{k + 1}}}  {head}", color=MARK if k else COUNT)
        if k:
            c.arrow((x - 0.55, 1.95), (x - 0.06, 1.95), color="muted")
    c.text((1.3, 2.3), STRUT + "natriumvety-")
    c.text((1.3, 1.8), STRUT + "karbonaatti")
    for y, words, colour in ((2.9, "CAS number", "mutedtext"), (2.45, "144-55-8", COUNT), (1.55, "InChIKey", "mutedtext"), (1.1, "in the same list", "ink")):
        c.text((4.35, y), STRUT + words, color=colour)
    c.rounded_rect(6.28, 1.35, 9.57, 2.75, 0.08, fill=tint(COUNT, 0.88), color=None)
    c.text((7.925, 2.35), STRUT + "UIIMBOGNXHQVGW-", color=COUNT)
    c.text((7.925, 1.8), STRUT + "UHFFFAOYSA-M", color=COUNT)
    c.label((10.9, 2.0), r"\mathrm{Na^{+}}", pos="center", color=MARK)
    skeleton(c, molecules.structure("structures/hydrogencarbonate.yaml"), (12.2, 1.95), 0.7)
