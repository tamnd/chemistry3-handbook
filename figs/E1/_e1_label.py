"""A pack, a page of a report and a hazard field, with invented names. No picture shows a brand, and a pack in a figure has
the word "example" on it, so that nobody takes its list for the list of a product."""

from chb.figlib import FILL, tint
from chb.figlib.tikz import text_size

STRUT = r"\strut "
LINE = 0.42                    # the height of one line of words, in cm


def _wide(words):
    """The width of a line, about: the estimate of the canvas is one for capitals, and small letters are narrower."""
    return 0.88 * text_size(words)[0]


def pack(c, x, y, w, h, name, lines=(), colour="#0F6868", head="Ingredients:", kind="box", example=True, marks=()):
    """A pack with its lower left corner at (x, y): the name in a coloured field on top, then the head and the lines of its
    label. kind is box, bottle or tube, and gives the lid. marks are the numbers of lines (from 0) with a coloured ground,
    for the lines that a text speaks about. Gives the middle of the left and of the right end of each line, so that a figure
    can put a line to its meaning there."""
    need = 1.0 + LINE * (len(lines) + bool(head) + example)
    if h < need:
        raise ValueError(f"the pack is {h} cm high, and its lines need {need:.2f} cm")
    for t in lines:
        if _wide(t) > w - 0.1:
            raise ValueError(f"the line {t!r} is wider than the pack")
    if kind == "bottle":
        c.path([(x + 0.36 * w, y + h), (x + 0.64 * w, y + h), (x + 0.64 * w, y + h + 0.45), (x + 0.36 * w, y + h + 0.45)], closed=True,
               color=colour, width=0.9, fill=tint(colour, 0.5))
    elif kind == "tube":
        c.path([(x + 0.3 * w, y), (x + 0.7 * w, y), (x + 0.66 * w, y - 0.4), (x + 0.34 * w, y - 0.4)], closed=True, color=colour, width=0.9,
               fill=tint(colour, 0.5))
    elif kind != "box":
        raise ValueError("a pack is a box, a bottle or a tube")
    c.rounded_rect(x, y, x + w, y + h, 0.05 if kind == "box" else 0.22, color=colour, width=1.1, fill="white", layer=FILL)
    c.rounded_rect(x + 0.1, y + h - 0.72, x + w - 0.1, y + h - 0.1, 0.08, color=None, fill=tint(colour, 0.78), layer=FILL)
    c.text((x + w / 2, y + h - 0.41), STRUT + name, pos="center")
    top, ends = y + h - 0.98, []
    if head:
        c.text((x + 0.12, top), STRUT + head, pos="right", color="mutedtext", gap=0)
        top -= LINE
    for k, t in enumerate(lines):
        if k in marks:
            c.path([(x + 0.07, top - 0.2), (x + w - 0.07, top - 0.2), (x + w - 0.07, top + 0.2), (x + 0.07, top + 0.2)], closed=True, color=None,
                   fill=tint(colour, 0.85), layer=FILL)
        c.text((x + 0.12, top), STRUT + t, pos="right", gap=0)
        ends.append(((x, top), (x + w, top)))
        top -= LINE
    if example:
        c.text((x + w - 0.12, y + 0.22), STRUT + "example", pos="left", color="mutedtext", gap=0)
    return ends


def report(c, x, y, w, title, rows, marks=(), value=0.62, colour="#0F6868"):
    """A page of a report, with its upper left corner at (x, y): the title, then rows of a name and a value. value is the
    place where the values begin, as a share of the width. marks are the rows with a coloured ground. Gives the lower edge."""
    h = 0.95 + 0.46 * len(rows)
    fold = 0.35
    c.path([(x, y), (x + w - fold, y), (x + w, y - fold), (x + w, y - h), (x, y - h)], closed=True, color="muted", width=0.8, fill="white", layer=FILL)
    c.path([(x + w - fold, y), (x + w - fold, y - fold), (x + w, y - fold)], color="muted", width=0.8)
    c.text((x + 0.15, y - 0.36), STRUT + title, pos="right", gap=0, color=colour)
    for k, (name, v) in enumerate(rows):
        at = y - 0.92 - 0.46 * k
        if k in marks:
            c.path([(x + 0.08, at - 0.22), (x + w - 0.08, at - 0.22), (x + w - 0.08, at + 0.22), (x + 0.08, at + 0.22)], closed=True, color=None,
                   fill=tint(colour, 0.85), layer=FILL)
        c.text((x + 0.15, at), STRUT + name, pos="right", gap=0)
        c.text((x + value * w, at), STRUT + v, pos="right", gap=0)
    return y - h


def warning(c, x, y, w, head, lines, colour="#BE123C"):
    """A field with a warning, with its upper left corner at (x, y): a triangle with its mark, the head, and the lines below.
    It is a field of this book and no hazard label: a hazard label has its pictogram and its words from the law. Gives the
    lower edge."""
    h = 0.85 + LINE * len(lines)
    c.rounded_rect(x, y - h, x + w, y, 0.1, color=colour, width=1.4, fill=tint(colour, 0.93), layer=FILL)
    c.path([(x + 0.18, y - 0.62), (x + 0.72, y - 0.62), (x + 0.45, y - 0.15)], closed=True, color=colour, width=1.2, fill="white")
    c.segment((x + 0.45, y - 0.29), (x + 0.45, y - 0.45), color=colour, width=1.3)
    c.circle((x + 0.45, y - 0.54), 0.02, color=colour, fill=colour, width=0.3)
    c.text((x + 0.88, y - 0.39), STRUT + head, pos="right", gap=0, color=colour)
    for k, t in enumerate(lines):
        c.text((x + 0.2, y - 0.88 - LINE * k), STRUT + t, pos="right", gap=0)
    return y - h


__all__ = ["LINE", "STRUT", "pack", "report", "warning"]
