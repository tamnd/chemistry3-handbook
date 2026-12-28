"""T2, Chapter 5, fig:cnv-history-reynolds. The tank of Reynolds from the side, after the words of his paper of 1883."""

from _t2 import GREY, STILL, SUGAR, WATER, words
from _t2_05 import BACK, FILL, page, person, rect, tint

from chb.figlib import FULL, figure

FOOT = 0.74                                                         # cm on the page


@figure("t2-05-history-reynolds", size=(FULL, 3.3), kind="drawing",
        alt="A long tank with glass sides stands on trestles high above the floor. In the tank lies a glass tube with a mouth like a "
            "trumpet, and a thread of colour runs through it. Outside the tank the pipe turns down to a tap near the floor, and a "
            "long lever reaches from the tap up to the tank. A person stands on a platform beside the tank.")
def views(c):
    page(c, FULL, 3.3)
    floor, x, y = 0.75, 3.7, 0.75 + 7 * FOOT
    top, end, mid = y + 1.5 * FOOT, x + 6 * FOOT, y + 0.75 * FOOT
    c.segment((0.6, floor), (13.0, floor), color="ink", width=1.2)
    # the trestles
    for a in (x + 0.5, end - 0.5):
        c.segment((a - 0.45, floor), (a, y), color=STILL, width=2.0)
        c.segment((a + 0.45, floor), (a, y), color=STILL, width=2.0)
        c.segment((a - 0.25, floor + 2.3), (a + 0.25, floor + 2.3), color=STILL, width=1.4)
    # the platform and an observer
    p = floor + 4 * FOOT
    c.segment((0.7, p), (3.1, p), color=STILL, width=2.4)
    for a in (0.95, 2.85):
        c.segment((a, floor), (a, p), color=STILL, width=1.6)
    person(c, 2.3, p + 0.05, 5.5 * FOOT * 0.78)
    # the tank with its water
    rect(c, x, y, end, top - 0.12, colour=None, fill=WATER, k=0.82, width=0, layer=BACK)
    c.path([(x, top), (x, y), (end, y), (end, top)], color="ink", width=1.5)
    # the tube: 4 ft 6 in with a trumpet at its left end
    a, r = end - 4.5 * FOOT, 0.10
    c.polygon([(a - 0.3, mid + 0.3), (a, mid + r), (end, mid + r), (end, mid - r), (a, mid - r), (a - 0.3, mid - 0.3)], fill="white", color="ink",
              width=0.9, layer=FILL)
    # the colour
    flask = (x + 0.28, top + 0.42)
    c.path([(flask[0] - 0.2, flask[1] + 0.45), (flask[0] - 0.2, flask[1]), (flask[0], flask[1] - 0.15), (flask[0] + 0.2, flask[1]), (flask[0] + 0.2, flask[1] + 0.45)],
           color="ink", width=0.9, fill=tint(SUGAR, 0.4), closed=True)
    c.path([(flask[0], flask[1] - 0.15), (flask[0], mid), (a - 0.2, mid)], color=SUGAR, width=1.4)
    c.segment((a - 0.2, mid), (end + 0.05, mid), color=SUGAR, width=1.0)
    # the iron pipe, the tap and the lever
    down = end + 0.55
    c.path([(end, mid), (down - 0.2, mid), (down - 0.05, mid - 0.06), (down, mid - 0.22), (down, mid - 7 * FOOT + 0.15)], color=GREY, width=3.6)
    tap = mid - 7 * FOOT + 0.55
    c.circle((down, tap), 0.17, fill=GREY, color="ink", width=0.8)
    c.segment((down, tap), (down + 0.75, top + 0.1), color="ink", width=1.5)
    # the names
    words(c, 9.7, 7.9, "a thin pipe lets the colour in", colour=SUGAR, pos="left")
    c.segment((4.85, 7.75), (4.25, 7.45), color=SUGAR, width=0.6)
    words(c, 9.6, 6.55, "the lever opens the tap", pos="right")
    words(c, 9.6, 6.15, "from above", pos="right")
    words(c, 9.6, 4.0, "The water falls 7 ft in", pos="right")
    words(c, 9.6, 3.6, "this pipe. The fall pulls", pos="right")
    words(c, 9.6, 3.2, "it through the glass tube.", pos="right")
    words(c, 9.6, 1.35, "the tap", pos="right")
    words(c, 1.9, p - 0.45, "the platform", colour="mutedtext")
    c.segment((x, y - 0.25), (x, y - 0.55), color="ink", width=0.6)
    c.segment((end, y - 0.25), (end, y - 0.55), color="ink", width=0.6)
    c.arrow((x, y - 0.4), (end, y - 0.4), color="ink", width=0.7, both=True)
    words(c, (x + end) / 2, y - 0.75, "6 ft")
    c.segment((x + 2.2, 0.35), (x + 2.2 + FOOT, 0.35), color="ink", width=1.6)
    words(c, x + 2.0, 0.32, "1 ft", pos="left")
