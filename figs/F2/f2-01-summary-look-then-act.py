"""F2, Chapter 1, fig:rsk-summary-map. Look, ask, change, and then act; anything new leads back to the start."""

from _f2_01 import CALM, HOT, OIL, WATER, frame, tint, words

from chb.figlib import FULL, figure

STEPS = (("look", ["energy, vapour,", "the way of a hand,", "the way out"], HOT), ("ask", ["how likely,", "how bad,", "and for whom?"], OIL),
         ("change", ["first the thing,", "then the way,", "then the body"], CALM), ("act", ["with help and", "the way out", "ready"], WATER))
W, G = 2.95, 0.533


@figure("f2-01-summary-look-then-act", size=(FULL, 2.1), kind="map",
        alt="Four boxes joined by arrows. Look: energy, vapour, the way of a hand, the way out. Ask: how likely, how bad, and for whom? Change: first the "
            "thing, then the way, then the body. Act: with help and the way out ready. A broken arrow leads from act back to look: more of it, another "
            "place, another person. This is new, so stop and look again.")
def look_then_act(c):
    c.view(0, 13.4, 0, 5.31)
    for i, (name, lines, colour) in enumerate(STEPS):
        x = i * (W + G)
        frame(c, x + 0.02, 2.25, x + W - 0.02, 5.2, colour, 1.4, tint(colour, 0.88))
        words(c, x + W / 2, 4.7, r"\textbf{" + name + "}", size="normalsize", color=colour)
        words(c, x + W / 2, 3.95, lines, step=0.45, size="small")
        if i < 3:
            c.arrow((x + W + 0.03, 3.72), (x + W + G - 0.05, 3.72), width=1.8)
    last = 3 * (W + G) + W / 2
    c.path([(last, 2.15), (last, 1.15), (W / 2, 1.15), (W / 2, 2.15)], color=HOT, width=1.6, dash="dashed", arrow="->")
    words(c, 6.7, 0.6, "more of it, another place, another person: this is new, so stop and look again", size="small", color=HOT)
