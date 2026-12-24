"""F7, Chapter 8, fig:wig-three-views. Clear damp air under a cloud, one molecule in its three patterns, and the count."""

from _f7 import page, tint
from _f7_08 import MODES, WATER, counted, pattern, rows, square

from chb.figlib import FULL, figure


@figure("f7-08-three-views-water-shakes", size=(FULL, 2.7), kind="three-views",
        alt="Three views of water vapour. What you see: a white cloud in a blue sky over the sea, with clear air under it. What the particles do: one molecule of water three times, with arrows for a bend, for both bonds longer, and for one bond longer and one shorter. What the symbols say: nine minus three minus three is three, and two A1 plus B2.")
def views(c):
    page(c, FULL, 2.7)
    for x, words in ((2.1, "what you see"), (6.9, "what the particles do"), (11.3, "what the symbols say")):
        c.text((x, 6.45), words)
    square(c, (0.4, 0.8), (3.9, 5.7), color=None, fill=tint("#38BDF8", 0.72))
    square(c, (0.4, 0.8), (3.9, 1.7), color=None, fill=tint("#0369A1", 0.35))
    for x, y, r in ((1.2, 4.55, 0.42), (1.75, 4.85, 0.58), (2.45, 4.75, 0.52), (3.0, 4.5, 0.38), (2.1, 4.45, 0.45)):
        c.circle((x, y), r, color=None, fill="white")
    square(c, (1.2, 4.08), (3.0, 4.5), color=None, fill="white")
    c.text((2.15, 2.8), "clear damp air", size="small")
    for k in range(3):
        pattern(c, "water", k, (6.9, 5.35 - 1.95 * k), 1.0, 0.62)
    n = counted("C2v", WATER)
    assert [int(round(n[q][0])) for q in ("all", "times", "turn", "vib")] == [9, 3, 3, 3] and len(MODES["water"]) == 3
    c.label((11.3, 4.3), "9 - 3 - 3 = 3", pos="center")
    c.label((11.3, 2.7), rows(n["rows"][3]), pos="center")
