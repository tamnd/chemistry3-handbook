"""F4, Chapter 12, fig:smi-shelf. From a drawing over a line, a key and a record to a bottle, and the check on the way back."""

from _f4_12 import COUNT, MARK, MINUS, molecules, mono, page, skeleton, tint
from _f4_label import bottle

from chb.figlib import FULL, figure

CAFFEINE = molecules.structure("structures/caffeine.yaml")


@figure("f4-12-from-line-to-shelf", size=(FULL, 3.0), aspect="auto", kind="map",
        alt="A way in a circle. From the drawing of caffeine to a line, to a key, to a record, and to a bottle with the number 58-08-2. The way back goes from the number on the label to a "
            "second source with a name and a formula, and from there to the drawing, with the question if it is the same molecule.")
def shelf(c):
    page(c, FULL, 3.0)
    skeleton(c, CAFFEINE, (1.65, 3.9), 0.72)
    assert CAFFEINE.smiles == "Cn1cnc2c1c(=O)" + "n(C)c(=O)n2C"
    boxes = ((3.35, 2.55, "a line", ("Cn1cnc2c1c(=O)", "n(C)c(=O)n2C"), MARK), (6.35, 2.65, "a key", ("RYYVLZVUVIJVGH-", "UHFFFAOYSA-N"), MINUS),
             (9.45, 1.45, "a record", ("CAS", "58-08-2"), COUNT))
    y = 5.9
    for x, w, name, words, col in boxes:
        c.rounded_rect(x, y - 0.5, x + w, y + 0.5, 0.08, fill=tint(col, 0.86), color=col, width=1.0)
        c.text((x + w / 2, y + 0.21), r"\strut " + mono(words[0]), size="small")
        c.text((x + w / 2, y - 0.21), r"\strut " + mono(words[1]), size="small")
        c.text((x + w / 2, y + 0.8), rf"\strut {name}", color=col)
        if x < 9:
            c.arrow((x + w + 0.05, y), (x + w + 0.4, y), color="muted", width=1.3)
    c.path([(1.65, 5.35), (1.65, y), (3.28, y)], color="muted", width=1.3, arrow="->")
    c.path([(10.97, y), (12.05, y), (12.05, 5.2)], color="muted", width=1.3, arrow="->")
    box = bottle(c, 12.05, 2.3, 2.1, 2.05, colour="#0F6868", cap=0.4)
    m = (box[1] + box[3]) / 2
    c.text((12.05, m + 0.3), r"\strut caffeine", size="small")
    c.text((12.05, m - 0.2), r"\strut " + mono("58-08-2"), size="small")
    y = 1.1
    c.path([(12.05, 2.2), (12.05, y), (9.05, y)], color=COUNT, width=1.5, arrow="->")
    c.rounded_rect(4.75, y - 0.55, 8.95, y + 0.55, 0.08, fill="white", color=COUNT, width=1.0)
    c.text((6.85, y + 0.22), r"\strut a second source:")
    c.text((6.85, y - 0.24), r"\strut name and $\mathrm{C_8H_{10}N_4O_2}$")
    c.path([(4.68, y), (1.65, y), (1.65, 2.3)], color=COUNT, width=1.5, arrow="->")
    c.text((6.85, 4.3), r"\strut find", color="mutedtext")
    c.arrow((6.1, 3.95), (7.6, 3.95), color="muted", width=1.3)
    c.text((6.85, 2.95), r"\strut check: the same molecule?", color=COUNT)
    c.arrow((7.6, 2.6), (6.1, 2.6), color=COUNT, width=1.5)
