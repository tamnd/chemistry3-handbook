"""M3, Chapter 4, problem 6. A bag of plastic film with a small cut at its edge."""

# names
from _m3 import CRACK, LINE, POLYMER, arrow, page, rect, says, soft, words

from chb.figlib import FULL, MARK, figure, tint
# end

H = 2.9


@figure("m3-04-problem-lid-of-a-bag", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a closed bag of plastic film with a sealed strip along its top. In the edge of the strip is one small cut, two millimetres deep. Two arrows pull the film apart on both sides of the cut. Right, the cut is shown larger, with its sharp end, and a dashed line shows the way of the tear down through the film.")
def bag(c):
    page(c, FULL, H)
    body = soft([(1.6, 5.7), (1.35, 3.6), (1.5, 1.3), (3.6, 1.0), (5.7, 1.3), (5.85, 3.6), (5.6, 5.7)], times=2)
    c.path(body, closed=True, color=POLYMER, width=1.3, fill=tint(POLYMER, 0.85))
    rect(c, 1.6, 5.7, 5.6, 6.5, colour=POLYMER, width=1.3, fill=tint(POLYMER, 0.62))
    for k in range(19):
        c.segment((1.8 + 0.2 * k, 5.78), (1.8 + 0.2 * k, 6.42), color=POLYMER, width=0.5)
    c.polygon([(3.95, 6.53), (4.03, 6.18), (4.11, 6.53)], fill="#ffffff", color=CRACK, width=1.4, layer=MARK)
    arrow(c, 3.6, 6.85, 2.6, 6.85)
    arrow(c, 4.5, 6.85, 5.5, 6.85)
    words(c, 3.6, 3.3, ["a bag of film,", "sealed along the top"], colour="mutedtext", line=0.44)
    c.circle((4.03, 6.2), 0.5, color=LINE, width=1.0, layer=MARK)
    c.segment((4.5, 6.35), (9.0, 6.3), color=LINE, width=0.8)
    c.segment((4.35, 5.82), (8.35, 2.35), color=LINE, width=0.8)
    # the cut, larger
    c.circle((10.1, 4.0), 2.45, fill=tint(POLYMER, 0.8), color=LINE, width=1.3)
    c.polygon([(9.55, 6.38), (10.1, 4.2), (10.65, 6.38)], fill="#ffffff", color=CRACK, width=1.8, layer=MARK)
    c.path([(10.1, 4.2), (10.1, 1.8)], color=CRACK, width=1.4, dash="dashed", layer=MARK)
    words(c, 10.35, 3.9, "the sharp end", pos="right", colour=CRACK)
    words(c, 9.95, 2.8, ["the way", "of the tear"], pos="left", colour="mutedtext", line=0.42)
    c.path([(9.1, 6.18), (9.1, 4.2)], arrow="<->", color="ink", width=1.0, layer=MARK)
    words(c, 9.05, 5.0, "2 mm", pos="left")
    says(c, 13.35, 0.3, "drawn; the size of the cut is invented")
