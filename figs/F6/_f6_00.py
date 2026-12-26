"""Shared by the six pictures of the long strip in the front matter of F6: a time line that runs down, with Europe on the left and all
other places on the right.

    Each event is (the year for its place on the line, the words of its date, what happened, the chapter).

The places of the dots are to scale inside one picture. The words are moved apart where dots stand too near, and a thin line joins each
text with its dot. The bar at the top is the whole time from 7000 BCE to 1945, always to the same scale, and the lit part is the time of
the picture. Every date stands in the chapter whose number is behind the words.
"""

import textwrap

from _f6 import GREY, INK, SLIP, SOURCE, STRUT, canvas

from chb.figlib import FULL, figure

W, H = 2.54 * FULL, 3.6
FIRST, LAST = -7000, 1945
LEAD, GAP = 0.33, 0.09                                 # between two lines of one text, and between two texts, in centimetres
WIDE = 36                                               # letters in a line


def date(y):
    return f"{-y} BCE" if y < 0 else str(y)


def lines(words, text, chapter):
    out = textwrap.wrap(f"{words}: {text}\u00a0({chapter})", WIDE, break_on_hyphens=False)
    out = [t.replace("\u00a0", " ") for t in out]
    n = len(words) + 1
    first = out[0]
    assert len(first) >= n, words
    out[0] = rf"\textbf{{{first[:n]}}}{first[n:]}"
    return out


def settle(want, high, top, low):
    """The upper edges of texts with the heights `high`, from the top down, each as near as possible to its wish and none on another."""
    total = sum(high)
    assert total <= top - low, f"no room: {total:.2f} of {top - low:.2f}"
    groups = []                                         # [indices, height, the best upper edge]
    for i, (w, h) in enumerate(zip(want, high, strict=True)):
        groups.append([[i], h, min(top, max(low + h, w + h / 2))])
        while len(groups) > 1 and groups[-2][2] - groups[-2][1] < groups[-1][2]:
            b, a = groups.pop(), groups.pop()
            n, m = len(a[0]), len(b[0])
            edge = (n * a[2] + m * (b[2] + a[1])) / (n + m)
            groups.append([a[0] + b[0], a[1] + b[1], min(top, max(low + a[1] + b[1], edge))])
    out = []
    for ids, _, edge in groups:
        for i in ids:
            out.append(edge)
            edge -= high[i]
    return out


def whole(c, first, last):
    """The bar with the whole time, and the lit part of it."""
    x0, x1, y = 1.55, W - 0.95, 2.54 * H - 0.3

    def at(v):
        return x0 + (x1 - x0) * (v - FIRST) / (LAST - FIRST)

    c.polygon([(x0, y - 0.1), (x1, y - 0.1), (x1, y + 0.1), (x0, y + 0.1)], color=GREY, fill="#F1F3F6", width=0.6)
    c.polygon([(at(first), y - 0.1), (at(last), y - 0.1), (at(last), y + 0.1), (at(first), y + 0.1)], color=SLIP, fill=SLIP, width=1.0)
    c.text((x0 - 0.12, y), STRUT + date(FIRST), pos="left", gap=0, color=GREY, size="footnotesize")
    c.text((x1 + 0.12, y), STRUT + date(LAST), pos="right", gap=0, color=GREY, size="footnotesize")


def draw(c, first, last, ticks, europe, others):
    canvas(c, FULL, H)
    whole(c, first, last)
    top, low, mid, half = 2.54 * H - 1.12, 0.06, W / 2, 0.62
    c.text((0.1, top + 0.32), STRUT + r"\textbf{Europe}", pos="right", gap=0, color=SOURCE, size="footnotesize")
    c.text((W - 0.1, top + 0.32), STRUT + r"\textbf{Other places}", pos="left", gap=0, color=SLIP, size="footnotesize")

    def at(v):
        return top - 0.12 - (top - low - 0.24) * (v - first) / (last - first)

    c.polygon([(mid - half, low), (mid + half, low), (mid + half, top + 0.1), (mid - half, top + 0.1)], color=GREY, fill="#F1F3F6", width=0.6)
    for t in ticks:
        for a, b in ((-half, -half + 0.1), (half - 0.1, half)):
            c.segment((mid + a, at(t)), (mid + b, at(t)), color=GREY, width=0.8)
        words = [str(abs(t)), "BCE"] if t < 0 else [str(t)]
        for k, word in enumerate(words):
            c.text((mid, at(t) - k * LEAD), STRUT + word, pos="center", gap=0, color=GREY, size="footnotesize")
    for events, side, colour in ((europe, -1, SOURCE), (others, 1, SLIP)):
        events = sorted(events, key=lambda e: e[0])
        texts = [lines(*e[1:]) for e in events]
        high = [LEAD * len(t) + GAP for t in texts]
        edges = settle([at(e[0]) for e in events], high, top + 0.05, low)
        for e, words, edge in zip(events, texts, edges, strict=True):
            y = edge - GAP / 2 - LEAD / 2
            x = 0.08 if side < 0 else mid + half + 0.75
            c.path([(mid + side * half, at(e[0])), (mid + side * (half + 0.18), at(e[0])), (mid + side * (half + 0.52), y), (mid + side * (half + 0.66), y)], color=colour, width=0.7)
            c.circle((mid + side * half, at(e[0])), 0.06, n=14, color=colour, fill=colour, width=0.4)
            for k, line in enumerate(words):
                if side < 0:
                    c.text((mid - half - 0.75, y - k * LEAD), STRUT + line, pos="left", gap=0, color=INK, size="footnotesize")
                else:
                    c.text((x, y - k * LEAD), STRUT + line, pos="right", gap=0, color=INK, size="footnotesize")


__all__ = ["FULL", "H", "draw", "figure"]
