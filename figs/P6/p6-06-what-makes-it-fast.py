"""P6, Chapter 6, fig:oph-fast. A surface with unpaired electrons, and the field at the two ends of a molecule."""

from _p6_06 import ENERGY, FACTOR, FULL, GREY, ODD, SMALL, STORE, arrow, electron, h2, hatch, page, rect, words

from chb.figlib import figure


@figure("p6-06-what-makes-it-fast", size=(FULL, 2.9), kind="drawing",
        alt="A solid on the left with five unpaired electrons at its surface, drawn as long arrows. A molecule of ortho hydrogen lies "
            "beside it with one end near. The arrow for the field is long at the near end and short at the far end. On the right "
            "the molecule has left as para.")
def f(c):
    page(c, FULL, 2.9)
    rect(c, 0.3, 0.8, 2.3, 6.6, color=STORE, fill=STORE, k=0.8, width=1.1)
    hatch(c, 0.3, 0.8, 1.7, 6.6, color=GREY, step=0.45, width=0.4)
    for y in (1.35, 2.5, 3.65, 4.8, 5.95):
        electron(c, 2.05, y, h=0.62)
    words(c, 0.3, 7.0, "a solid", pos="right", color=STORE)
    words(c, 2.6, 7.0, "unpaired electrons", pos="right", size=SMALL, color=FACTOR)
    y = 3.65
    h2(c, 4.0, y, True, r=0.55)
    near, far = 4.0 - 0.47, 4.0 + 0.47
    c.segment((near, y + 0.85), (near, y + 2.25), color=ENERGY, width=2.4, arrow="->")
    c.segment((far, y + 0.85), (far, y + 1.35), color=ENERGY, width=1.4, arrow="->")
    words(c, 4.8, y + 1.95, "the field: strong at the near end,", pos="right", size=SMALL, color=ENERGY)
    words(c, 4.8, y + 1.5, "weaker at the far end", pos="right", size=SMALL, color=ENERGY)
    words(c, 4.0, y - 0.95, "ortho, $J=1$", color=ODD)
    arrow(c, (5.6, y), (8.3, y), color=STORE, width=1.8)
    words(c, 6.95, y - 0.4, "the spins get", size=SMALL, color=GREY)
    words(c, 6.95, y - 0.8, "out of step", size=SMALL, color=GREY)
    h2(c, 10.2, y, False, r=0.55)
    words(c, 10.2, y - 0.95, "para, $J=0$", color="#1D4ED8")
    words(c, 11.4, y + 0.2, "and 171 K", pos="right", size=SMALL, color=ENERGY)
    words(c, 11.4, y - 0.2, "set free", pos="right", size=SMALL, color=ENERGY)
    words(c, 6.8, 0.4, "No bond breaks. One spin turns over, and the other one does not.", size=SMALL, color=GREY)
