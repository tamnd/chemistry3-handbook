"""F4, Chapter 1, fig:nam-barrels. The two barrels in an attic in Shipley, 1858: gypsum and white arsenic. The only label is on
the base of one of them, where nobody looks."""

from _f4_names import COUNT, MARK, MINUS, STRUT, page, tint

from chb.figlib import FULL, figure

WOOD = "#C9A36B"


def barrel(c, x, y, w=2.0, h=2.7):
    r = w / 2
    side = [(-0.82, 0), (-0.96, 0.25), (-1, 0.5), (-0.96, 0.75), (-0.82, 1)]
    pts = [(x + r * a, y + h * b) for a, b in side] + [(x - r * a, y + h * b) for a, b in reversed(side)]
    c.polygon(pts, fill=tint(WOOD, 0.45), width=1.1)
    for b, a in ((0.2, 0.94), (0.8, 0.94)):
        c.path([(x - r * a, y + h * b), (x + r * a, y + h * b)], width=2.2, color="muted")


@figure("f4-01-label-on-the-base", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="On the left are two barrels that look the same. Somebody asks for daft, and nothing on the barrels answers. On the "
            "right is the base of one barrel, with a label that says arsenic. The other barrel held gypsum.")
def label_on_the_base(c):
    page(c, FULL, 2.3)
    for x, w, words in ((0.1, 6.4, "what the assistant saw"), (6.9, 6.4, "the base of one of them")):
        c.rounded_rect(x, 0.85, x + w, 5.75, 0.12, color="muted", width=0.8, fill="white")
        c.text((x + w / 2, 0.42), STRUT + words)
    for x in (1.9, 4.7):
        barrel(c, x, 1.25)
    c.text((3.3, 5.05), STRUT + "``Some daft, please.''", color=COUNT)
    x, y = 10.1, 2.75
    c.circle((x, y), 1.3, fill=tint(WOOD, 0.45), width=1.1)
    for d in (-0.65, 0, 0.65):
        r = (1.3 ** 2 - d ** 2) ** 0.5
        c.path([(x + d, y - r), (x + d, y + r)], width=0.6, color="muted")
    c.polygon([(x - 1.0, y - 0.32), (x + 1.0, y - 0.32), (x + 1.0, y + 0.32), (x - 1.0, y + 0.32)], fill="white", color=MINUS, width=1.0)
    c.text((x, y), STRUT + "ARSENIC", color=MINUS)
    c.text((x, 5.15), STRUT + "one held gypsum,", color=MARK)
    c.text((x, 4.6), STRUT + "one held a strong poison", color=MINUS)
