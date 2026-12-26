"""B2, Chapter 10, fig:rsp-lab-cards. The strip with its volts, some of the cards, and price tags."""

from _b2_10 import AIR, CYT, ELECTRON, NAD, PROTON, Q, SMALL, card, cyt, page, proton, rect, say, tint, volts, water
from chb.figlib import FULL, figure

H = 2.5


@figure("b2-10-lab-ladder-of-cards", size=(FULL, H), kind="drawing",
        alt="A long strip with marks from minus 0.3 to plus 0.8 volts. Below it hang four cards at their places: NADH, Q, cytochrome c and water. In "
            "the first fall, between NADH and Q, lie four price tags side by side above the strip, and a small gap is left.")
def draw(c):
    page(c, FULL, H)
    x = lambda e: 0.9 + 10 * (e + 0.35)
    c.segment((x(-0.35), 3.4), (x(0.85), 3.4), width=1.6)
    for k in range(-3, 9):
        c.segment((x(k / 10), 3.4), (x(k / 10), 3.25), width=0.9)
        if k % 2 == 0 and k < 8:
            say(c, x(k / 10), 3.02, ("$-$" if k < 0 else "+" if k else "") + f"{abs(k) / 10:.1f}", size=SMALL)
    say(c, 13.35, 3.75, "V", "left")
    for e, w in ((NAD, "NADH"), (Q, "Q"), (CYT, r"cyt.\ \textit{c}"), (AIR, "water")):
        c.segment((x(e), 3.4), (x(e), 2.55 if e != CYT else 2.55), color=ELECTRON, width=1.0, dash="dashed")
        card(c, x(e) - 0.8, 1.05, x(e) + 0.8, 2.55, ELECTRON)
        say(c, x(e), 2.05, w)
        say(c, x(e), 1.55, volts(e), size=SMALL)
    for k in range(4):
        a = x(NAD) + 0.9 * k
        rect(c, a, 3.55, a + 0.9, 4.45, tint(PROTON, 0.75), PROTON, 1.0)
        proton(c, a + 0.45, 4.0, 0.16)
    c.segment((x(NAD), 4.7), (x(Q), 4.7), width=0.9)
    for e in (NAD, Q):
        c.segment((x(e), 4.6), (x(e), 4.8), width=0.9)
    say(c, (x(NAD) + x(Q)) / 2, 5.05, "7.8 cm on your strip: four tags fit")
    say(c, 9.6, 4.35, "one tag, 1.8 cm: the price of one charge", color=PROTON)
    say(c, 6.9, 0.5, "drawn at half the size", color="mutedtext")
