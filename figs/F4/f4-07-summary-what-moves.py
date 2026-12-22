"""F4, Chapter 7, fig:arr-summary. What moves along each arrow: a map of the chapter with five fields."""

from _f4_arrows import INK, arrow
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, tint

H = 2.85
FIELDS = [("whole substances", ("one-way", "both-ways"), ("used up", "in balance"), 0.15, 3.85, 5.0),
          ("two electrons", ("curved",), ("a pair",), 5.4, 3.85, 2.5),
          ("one electron", ("hook",), ("half a pair",), 8.15, 3.85, 2.5),
          ("your thoughts", ("backward",), ("made from?",), 10.9, 3.85, 2.4),
          ("nothing at all", ("resonance", "dipole", "crossed", "metal", "length"),
           ("two drawings", "to plus", "to minus", "a gift", "a length"), 0.15, 0.2, 13.15)]


@figure("f4-07-summary-what-moves", size=(FULL, H), aspect="auto", kind="map",
        alt="Five fields with the question what moves. Whole substances: the plain arrow and the two half arrows. Two electrons: the "
            "curved arrow. One electron: the hook. Your thoughts: the open double arrow. Nothing at all: the arrow between drawings, the "
            "two arrows of a dipole, the donor arrow and the arrow that measures a length.")
def summary_what_moves(c):
    page(c, FULL, H)
    for head, kinds, words, x, y, w in FIELDS:
        c.rounded_rect(x, y, x + w, y + 3.2, 0.12, color="muted", width=0.7, fill=tint(INK, 0.93) if head != "nothing at all" else None)
        c.text((x + w / 2, y + 2.75), STRUT + head, pos="center")
        step = w / len(kinds)
        for i, (kind, word) in enumerate(zip(kinds, words, strict=True)):
            m = x + step * (i + 0.5)
            arrow(c, kind, (m - 0.65, y + 1.6), 1.3, INK, 1.1)
            c.text((m, y + 0.6), STRUT + word, pos="center", color="muted")
            if kind == "length":
                for e in (-0.65, 0.65):
                    c.segment((m + e, y + 1.35), (m + e, y + 1.85), color="muted", width=0.6)
