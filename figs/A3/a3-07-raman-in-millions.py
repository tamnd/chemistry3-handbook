"""A3, Chapter 7, fig:ift-millions. A thousand dots of a thousand photons each, and one photon that has changed."""

from _a3_07 import GREEN, WRONG, frame, page, say
from chb.figlib import FULL, figure


@figure("a3-07-raman-in-millions", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="A field of a thousand small green dots, each for a thousand photons. One dot has a ring around it, and an enlarged view shows that among its thousand photons a single one has another colour.")
def raman_in_millions(c):
    page(c, FULL, 2.8)
    g = frame(c, (0, 40), (0, 25), (0.3, 1.0, 8.6, 6.6))
    for a in range(40):
        for b in range(25):
            c.circle(tuple(g(a + 0.5, b + 0.5)), 0.055, fill=GREEN, color=None, width=0)
    ring = g(31.5, 15.5)
    c.circle(tuple(ring), 0.14, fill=None, color=WRONG, width=1.4)
    c.segment((ring[0] + 0.12, ring[1] + 0.1), (9.4, 6.2), color=WRONG, width=0.8)
    c.segment((ring[0] + 0.12, ring[1] - 0.1), (9.4, 1.6), color=WRONG, width=0.8)
    c.rounded_rect(9.3, 1.4, 13.2, 6.4, 0.2, color=WRONG, width=1.2, fill="white")
    h = frame(c, (0, 31), (0, 40), (9.5, 1.6, 13.0, 6.2))
    left = 1000
    for b in range(33):
        for a in range(31):
            if left:
                p, one = tuple(h(a + 0.5, 40 * (32.5 - b) / 33)), (a, b) == (18, 14)
                c.circle(p, 0.095 if one else 0.032, fill="#A16207" if one else GREEN, color="ink" if one else None, width=0.9 if one else 0)
                left -= 1
    say(c, 4.45, 0.55, "one million scattered photons, a thousand in each dot", small=True, hue="muted")
    say(c, 11.25, 0.9, "one dot", small=True, hue="muted")
