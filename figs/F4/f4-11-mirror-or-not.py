"""F4, Chapter 11, fig:han-same-or-not. Two drawings with the same skeleton: the same, mirror images, or neither."""

from _f4_11 import BAD, GOOD, PLACE, page, tint

from chb.figlib import FULL, figure


def box(c, x, y, w, lines, color, fill=0.92):
    h = 0.28 + 0.46 * len(lines)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=color, fill=tint(color, fill), width=0.9)
    for k, s in enumerate(lines):
        c.text((x, y + (len(lines) - 1) * 0.23 - 0.46 * k), rf"\strut {s}", size="small")
    return h / 2


@figure("f4-11-mirror-or-not", size=(FULL, 2.35), aspect="auto", kind="map",
        alt="A decision tree with two questions. Start: two drawings with the same skeleton, a letter at every centre; when the two ends of the "
            "molecule are equal, a row of letters may also be read from the other end. Are the rows equal? Yes: one substance. No: is every letter "
            "the other one? Yes: mirror images, two substances. No: two substances that are no mirror images.")
def mirror_or_not(c):
    page(c, FULL, 2.35)
    y1, y2, y3 = 5.2, 3.05, 0.85
    first = box(c, 4.2, y1, 7.9, ["Same atoms, same bonds. Write the letters as a row.", "Equal ends? Then a row may be read from both ends."], PLACE[3])
    a = box(c, 4.2, y2, 4.6, ["Are the two rows equal?"], PLACE[4])
    b = box(c, 4.2, y3, 4.6, ["Is every letter the other one?"], PLACE[4])
    c.arrow((4.2, y1 - first), (4.2, y2 + a), color="mutedtext", width=1.1)
    c.arrow((4.2, y2 - a), (4.2, y3 + b), color="mutedtext", width=1.1)
    c.text((4.4, (y2 + y3) / 2), "no", color="mutedtext", size="small", pos="right")
    for y, lines, col in ((y2, ["one substance"], GOOD), (y3 + 0.42, ["mirror images: two substances"], BAD),
                          (y3 - 0.42, ["two substances, no mirror images"], PLACE[1])):
        box(c, 10.6, y, 5.3, lines, col)
        c.arrow((6.5, y2 if y == y2 else y3), (7.95, y), color="mutedtext", width=1.1)
        c.text((7.2, y + 0.24 if y != y3 - 0.42 else y - 0.12), "no" if y == y3 - 0.42 else "yes", color="mutedtext", size="small")
