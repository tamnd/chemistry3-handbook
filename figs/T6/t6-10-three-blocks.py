"""T6, Chapter 10, section 3. Film, pore and reaction in seconds for three beads."""

# names
from _t6 import GREY, page, rect, says, tint, words
from _t6_10 import FILM, PORE, REACT, bar, bead

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-10-three-blocks", size=(FULL, H), kind="graph",
        alt="Three bars of waiting time, each cut into a grey film, a brown pore and a green reaction. For the bead of 0.2 millimetre the reaction has more than half of 1.8 seconds. For 1 millimetre film and pore have most of 8.3 seconds. For 4 millimetres, on a shorter scale, the reaction is a thin rest of 43 seconds.")
def way(c):
    page(c, FULL, H)
    words(c, 1.0, 6.9, "bead")
    words(c, 12.3, 6.9, "sum, s")
    for k, (d, scale, name) in enumerate(((0.0002, 1.05, "0.2 mm"), (0.001, 1.05, "1 mm"), (0.004, 0.2015, "4 mm"))):
        parts = bead(d)
        y = 5.45 - 1.6 * k
        words(c, 1.0, y + 0.4, name)
        bar(c, 2.2, y, tuple(zip(parts, (FILM, PORE, REACT))), scale, h=0.8, names=(None, None, None) if k == 0 else (f"{parts[0]:.1f}", f"{parts[1]:.1f}", "1" if k == 1 else None))
        words(c, 12.3, y + 0.4, f"{sum(parts):.1f}")
    words(c, 4.3, 5.85, "0.2 film, 0.5 pore, 1 reaction", pos="right", colour="mutedtext")
    c.segment((0.4, 3.62), (12.9, 3.62), color=GREY, width=0.8, dash="dashed")
    words(c, 6.4, 3.35, "below this line the scale is about five times shorter", colour="mutedtext", line=0.4)
    for k, (colour, name) in enumerate(((FILM, "film"), (PORE, "pore"), (REACT, "reaction"))):
        rect(c, 2.2 + 2.3 * k, 0.75, 2.6 + 2.3 * k, 1.15, colour=colour, width=1.0, fill=tint(colour, 0.6))
        words(c, 2.8 + 2.3 * k, 0.95, name, pos="right")
    says(c, 13.35, 0.35, "computed")
