"""M3, Chapter 4, section 3. Two tests and two orders: hardness by scratching, strength by pulling."""

# names
from _m3 import CERAMIC, CRACK, METAL, arrow, page, rect, says, words
from _m3_04 import TINTS, flat_bar, pulls

from chb.figlib import FULL, figure, tint
# end

H = 3.0


@figure("m3-04-hard-is-not-strong", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left a point that scratches a plate, and the order by hardness on the scale of Mohs: glass 5.5 at the top, steel 4 to 4.5, copper 2.5 to 3. Right a bar that is pulled, and the order by tensile strength: steel 405 to 486 megapascals, copper 209 to 260, glass 41 at the bottom. Lines join the same materials, and the line of glass goes from the top on the left to the bottom on the right.")
def hard(c):
    page(c, FULL, H)
    # the scratch
    rect(c, 0.5, 3.0, 3.0, 3.55, colour=METAL, width=1.0, fill=tint(METAL, 0.6))
    c.path([(0.75, 3.55), (0.95, 3.4), (1.9, 3.4)], color=CRACK, width=2.0)
    c.polygon([(1.9, 3.42), (1.72, 4.0), (2.45, 4.6), (2.75, 4.3)], fill=tint(CERAMIC, 0.55), color=CERAMIC, width=1.1)
    arrow(c, 2.75, 3.95, 3.35, 3.95)
    words(c, 1.75, 2.45, "one body scratches", colour="mutedtext")
    words(c, 1.75, 2.05, "the other", colour="mutedtext")
    # the pull
    flat_bar(c, 12.1, 2.9, 4.7, 0.5)
    pulls(c, 12.1, 2.9, 4.7, size=0.45)
    words(c, 12.1, 2.05, "a bar is pulled", colour="mutedtext")
    # the two orders
    words(c, 4.9, 6.95, r"\textbf{by hardness}")
    words(c, 9.6, 6.95, r"\textbf{by strength}")
    rows = {"glass": (5.7, 1.7, CERAMIC, "5.5", "41 MPa"), "steel": (3.7, 5.7, METAL, "4 to 4.5", "405 to 486 MPa"), "copper": (1.7, 3.7, "#7C2D12", "2.5 to 3", "209 to 260 MPa")}
    for name, (a, b, colour, hardness, strength) in rows.items():
        for x, y, t in ((4.9, a, hardness), (9.6, b, strength)):
            c.rounded_rect(x - 1.25, y - 0.55, x + 1.25, y + 0.55, 0.12, color=colour, width=1.1, fill=tint(colour, 0.88))
            words(c, x, y, [rf"\textbf{{{name}}}", t], line=0.44)
        c.segment((6.2, a), (8.3, b), color=colour, width=2.4)
    says(c, 13.35, 0.3, "measured, by the class and by others")
