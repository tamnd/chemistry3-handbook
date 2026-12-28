"""M3, Chapter 4, wrong ideas. Glass wins against copper in a scratch, and copper wins in a fall."""

# names
from _m3 import CERAMIC, arrow, page, panel, rect, says, words

from chb.figlib import FULL, MARK, figure, tint
# end

H = 3.1
COPPER = "#9A3412"


@figure("m3-04-error-strong-means-hard", size=(FULL, H), aspect="auto", kind="story",
        alt="Two contests between a copper plate and a glass plate. Left, the scratch: a corner of glass draws a groove into the copper, and the glass has no mark. Glass wins. Right, the fall: the copper plate lies on the floor with a dent, and the glass plate lies in pieces. Copper wins.")
def contests(c):
    page(c, FULL, H)
    panel(c, 0.4, 1.0, 6.5, 7.5, r"\textbf{the scratch}")
    panel(c, 7.0, 1.0, 13.1, 7.5, r"\textbf{the fall}")
    # the scratch
    rect(c, 1.2, 3.1, 5.7, 3.8, colour=COPPER, width=1.1, fill=tint(COPPER, 0.55))
    c.polygon([(1.7, 3.84), (3.4, 3.84), (3.4, 3.56), (1.9, 3.56)], fill="#ffffff", color=COPPER, width=0.9, layer=MARK)
    c.polygon([(3.4, 3.58), (3.15, 4.7), (4.4, 5.9), (5.05, 5.25)], fill=tint(CERAMIC, 0.6), color=CERAMIC, width=1.3, layer=MARK)
    arrow(c, 4.6, 4.55, 5.6, 4.55)
    words(c, 3.1, 5.5, "glass", colour=CERAMIC, pos="left")
    words(c, 5.6, 2.75, "copper", colour=COPPER, pos="left")
    words(c, 3.45, 1.85, r"copper has a groove: \textbf{glass wins}")
    # the fall
    for x0, x1 in ((7.5, 9.8), (10.3, 12.6)):
        c.segment((x0, 3.1), (x1, 3.1), color="ink", width=1.6)
        c.path([((x0 + x1) / 2, 6.3), ((x0 + x1) / 2, 4.6)], arrow="->", color="mutedtext", width=1.2, dash="dashed")
    c.path([(7.75, 3.22), (8.35, 3.22), (8.65, 3.42), (8.95, 3.22), (9.55, 3.22), (9.55, 3.46), (9.0, 3.46), (8.65, 3.66), (8.3, 3.46), (7.75, 3.46)], closed=True, color=COPPER, width=1.1, fill=tint(COPPER, 0.55))
    for pts in (((10.4, 3.15), (11.0, 3.15), (10.85, 3.45), (10.45, 3.4)), ((11.1, 3.15), (11.45, 3.15), (11.3, 3.75)), ((11.55, 3.15), (12.0, 3.15), (11.95, 3.42), (11.6, 3.38)), ((12.1, 3.15), (12.5, 3.15), (12.35, 3.6), (12.2, 3.5))):
        c.polygon(list(pts), fill=tint(CERAMIC, 0.6), color=CERAMIC, width=1.1)
    words(c, 8.65, 2.75, "copper", colour=COPPER)
    words(c, 11.45, 2.75, "glass", colour=CERAMIC)
    words(c, 10.05, 1.85, r"glass is in pieces: \textbf{copper wins}")
    says(c, 13.35, 0.3, "drawn, to think about and not to try")
