"""P4, Chapter 9, fig:alo-energy-comes-from-others. Three acts: a hit gives energy, the molecule keeps it, then it opens or loses it."""

from _p4_09 import COOL, FORMED, FULL, HOT, INK, M, SMALL, blob, card, halves, page, partner, text, tint

from chb.figlib import figure

H = 2.75
X = (2.3, 6.7, 11.1)


@figure("p4-09-energy-comes-from-others", size=(FULL, H), kind="particles",
        alt="Three acts. Act 1, a partner M hits a cool molecule and leaves slowly, and the molecule is hot. Act 2, the hot molecule shakes and nobody is near. Act 3, two ways: it falls "
            "into two pieces, or a second hit makes it cool again and the partner leaves fast.")
def acts(c):
    page(c, FULL, H)
    for i, (x, words) in enumerate(zip(X, ("A hit gives.", "The molecule keeps.", "It opens, or it loses."), strict=True)):
        card(c, x - 2.05, 0.3, x + 2.05, 6.7)
        text(c, x - 1.85, 6.3, str(i + 1), INK, "right", gap=0)
        text(c, x + 0.15, 6.3, words, INK, size=SMALL)
    x = X[0]
    partner(c, x - 1.55, 5.2, go=(1.05, -0.3), width=2.0)
    blob(c, x + 0.75, 4.55, 0.22)
    text(c, x + 0.75, 3.9, "cool", COOL, size=SMALL)
    c.arrow((x, 3.65), (x, 3.05), color=INK, width=1.0)
    blob(c, x + 0.75, 1.85, 0.22, hot=True)
    text(c, x + 0.75, 0.95, "hot", HOT, size=SMALL)
    partner(c, x - 0.55, 2.35, go=(-0.45, 0.3), width=0.9)
    text(c, x - 1.05, 1.55, "slower", M, size=SMALL)
    x = X[1]
    blob(c, x, 3.75, 0.36, hot=True)
    text(c, x, 2.2, "The energy walks about", INK, size=SMALL)
    text(c, x, 1.76, "in the molecule.", INK, size=SMALL)
    x = X[2]
    c.segment((x - 1.75, 3.35), (x + 1.75, 3.35), color="muted", width=0.6, dash="dashed")
    halves(c, x, 4.85, 0.25, 0.7, 15)
    text(c, x, 3.72, "it falls apart", FORMED, size=SMALL)
    blob(c, x - 0.75, 2.05, 0.22)
    partner(c, x + 0.35, 2.3, go=(1.05, 0.3), width=2.0)
    text(c, x + 0.95, 1.55, "faster", M, size=SMALL)
    text(c, x, 0.8, "the next hit cools it", COOL, size=SMALL)
    assert tint
