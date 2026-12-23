"""Shared by two figures of E1 Chapter 14: the page of a problem and its repaired form, field by field."""

from _e1_14 import box, say


def filled(c, rows, x0=0.25, x1=10.55, top=8.4, marks=()):
    """A page with its fields from top to bottom. rows are (name, lines). marks are the names of the fields with a coloured ground. Gives the lower edge."""
    y, places = top - 0.12, []
    for name, lines in rows:
        h = 0.26 + 0.46 * max(1, len(lines))
        places.append((name, lines, y - h, y))
        y -= h + 0.1
    box(c, x0, y - 0.02, x1, top, width=1.2)
    for name, lines, a, b in places:
        box(c, x0 + 0.15, a, x1 - 0.15, b, fill="#E3F1EC" if name in marks else "#F8FAFC", colour="muted", width=0.7)
        say(c, x0 + 0.3, b - 0.35, name, "#1D4ED8", "right")
        for k, words in enumerate(lines):
            say(c, x0 + 2.3, b - 0.35 - 0.46 * k, words, pos="right")
    return y - 0.02


__all__ = ["filled"]
