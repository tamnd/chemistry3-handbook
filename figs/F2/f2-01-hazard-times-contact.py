"""F2, Chapter 1, fig:rsk-three-links. The thing, the way and the body: a risk needs all three."""

from _f2_01 import CALM, HOT, WAY, frame, tint, words

from chb.figlib import FULL, figure

LINKS = (("the thing", "What harm can it do?", "a sharp blade", "take another thing", HOT), ("the way", "How does it get there?", "a hand in the foam", "close the way", WAY),
         ("the body", "What does it meet there?", "a bare finger", "protect the body", CALM))


@figure("f2-01-hazard-times-contact", size=(FULL, 1.95), kind="map",
        alt="Three boxes joined by arrows. The thing: what harm can it do? The way: how does it get there? The body: what does it meet there? Under "
            "each stands an example of the knife and the change that breaks the chain: take another thing, close the way, protect the body.")
def three_links(c):
    c.view(0, 13.4, 0, 4.95)
    for i, (name, ask, case, change, colour) in enumerate(LINKS):
        x = 0.05 + 4.65 * i
        frame(c, x, 2.3, x + 4.0, 4.85, colour, 1.3, tint(colour, 0.9))
        words(c, x + 2.0, 4.4, name, size="normalsize", color=colour)
        words(c, x + 2.0, 3.6, ask, size="small")
        words(c, x + 2.0, 2.85, case, size="small", color="mutedtext")
        if i < 2:
            c.arrow((x + 4.05, 3.6), (x + 4.6, 3.6), width=1.8)
        c.arrow((x + 2.0, 1.15), (x + 2.0, 2.2), color=CALM, width=1.4, dash="dashed")
        frame(c, x + 0.35, 0.1, x + 3.65, 1.05, CALM, 1.0)
        words(c, x + 2.0, 0.57, change, size="small")
