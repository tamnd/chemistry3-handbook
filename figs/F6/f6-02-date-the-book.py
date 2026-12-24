"""F6, Chapter 2, fig:alc-date-the-book. Five clues for one invented book. The moving one is interactive/date-the-book."""

from _f6_02 import FULL, SLIP, SOURCE, TODAY, W, figure, page, say, tint, when

LOW, HIGH = 750, 1300
CLUES = (("the copy is dated 1250", LOW, 1250), ("it quotes a translation of 860", 860, HIGH), ("a list of 987 names it", LOW, 987),
         ("a writer who died in 925 quotes it", LOW, 925), ("the title page: a man who died in 815", LOW, 815))


@figure("f6-02-date-the-book", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Five bars over the years 750 to 1300. Copy dated 1250: before 1250. Quotes a translation of 860: after 860. Named in a list of 987: before 987. Quoted by a writer who died in 925: before 925. "
            "Title page, a man who died in 815: before 815, in another colour. The last bar has what the first four leave: 860 to 925.")
def clues(c):
    page(c, FULL, 2.9)
    at = when(c, 5.6, W - 0.5, 0.75, LOW, HIGH, (800, 900, 1000, 1100, 1200, 1300))
    good = CLUES[:4]
    first, last = max(a for _, a, _ in good), min(b for _, _, b in good)
    assert (first, last) == (860, 925) and CLUES[4][2] < first
    for year in (first, last):
        c.segment((at(year), 0.8), (at(year), 6.95), color=TODAY, width=0.9, dash="dashed")
    for k, (words, a, b) in enumerate(CLUES):
        y, colour = 6.55 - 0.9 * k, SLIP if k == 4 else SOURCE
        say(c, 0.1, y, f"{k + 1}  " + words, pos="right", color=colour)
        c.polygon([(at(a), y - 0.2), (at(b), y - 0.2), (at(b), y + 0.2), (at(a), y + 0.2)], color=colour, fill=tint(colour, 0.7), width=0.9)
    y = 1.75
    say(c, 0.1, y, r"\textbf{clues 1 to 4 together}", pos="right", color=TODAY)
    c.polygon([(at(first), y - 0.24), (at(last), y - 0.24), (at(last), y + 0.24), (at(first), y + 0.24)], color=TODAY, fill=TODAY, width=0.9)
    say(c, at(last) + 0.2, y, "860 to 925", pos="right", color=TODAY)
