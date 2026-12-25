"""Shared by the figures of B3: the page in centimetres, the colours, the marks of right and wrong and the two numbers of the volume.

    page(c, 5.35, 2.4)
    hook(c, 2.0, 3.0); cross(c, 3.0, 3.0)         # right, wrong
    note(c, 13.2, 0.3)                            # "invented for this page"
    one_in(1e-7)                                  # "one in 10 million"
    table(c, 0.3, 5.0, [3, 4, 4], [["", "seen", "open"], ["1944", "...", "..."]])

The letters of DNA have their colours and shapes in _b3_strand.py, and the numbers of the volume are in _b3_numbers.py.
"""

from chb.figlib import tint

DNA, RNA, PROTEIN, WATER = "#1E3A8A", "#86198F", "#0F6868", "#BFD9EC"        # the colours of the families, as in B1
SULFUR, PHOSPHORUS = "#CA8A04", "#C2410C"
RIGHT, WRONG = "#0F6868", "#BE123C"
GREY, EDGE = "#6B7280", "#4B5563"
STRUT = r"\strut "                       # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def note(c, x, y, words="invented for this page", pos="left"):
    """What the numbers of a figure are: computed, measured or invented for this page. Its right end is at (x, y)."""
    c.text((x, y), STRUT + words, pos=pos, color="mutedtext", gap=0)


def one_in(share):
    """A share of errors in words, with two figures: 1e-7 is "one in 10 million"."""
    n = 1 / share
    for size, name in ((1e9, " billion"), (1e6, " million"), (1, "")):
        if n >= 0.9995 * size:
            v = float(f"{n / size:.2g}")
            return "one in " + (f"{v:.0f}" if v >= 10 or v == int(v) else f"{v:.1f}") * (v < 10000) + f"{v:,.0f}" * (v >= 10000) + name
    raise ValueError("a share is at most 1")


def table(c, x, y, widths, rows, line=0.55, head=True, inks=None):
    """A table with its upper left corner at (x, y). rows are lists of words; "+" is the mark of a right thing and "-" that of a
    wrong one. The first column stands at the left, the others in the middle. inks gives the colour of a row by its number."""
    left = [x + sum(widths[:k]) for k in range(len(widths))]
    for j, row in enumerate(rows):
        if len(row) != len(widths):
            raise ValueError(f"row {j} has {len(row)} words for {len(widths)} columns")
        v = y - (j + 0.5) * line
        ink = "mutedtext" if head and j == 0 else (inks or {}).get(j, "ink")
        for k, w in enumerate(row):
            m = left[k] + widths[k] / 2
            if w == "+":
                hook(c, m, v, 0.14)
            elif w == "-":
                cross(c, m, v, 0.11)
            elif w and k == 0:
                c.text((x + 0.1, v), STRUT + w, pos="right", color=ink, gap=0)
            elif w:
                c.text((m, v), STRUT + w, color=ink, gap=0)
        c.segment((x, y - (j + 1) * line), (x + sum(widths), y - (j + 1) * line), color="ink" if head and j == 0 else "#D5D9DE", width=0.9 if head and j == 0 else 0.6)


__all__ = ["DNA", "EDGE", "GREY", "PHOSPHORUS", "PROTEIN", "RIGHT", "RNA", "STRUT", "SULFUR", "WATER", "WRONG", "cross", "hook", "note", "one_in", "page", "table", "tint"]
