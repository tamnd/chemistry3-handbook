"""E1, Chapter 11, fig:led-points-that-glow. White, red, black, yellow on a screen with gates and on one with points that glow."""

from _e1 import page
from _e1_11 import LIGHT, box, words

from chb.figlib import FULL, figure, tint

PLACES = (("white", "RGB"), ("red", "R"), ("black", ""), ("yellow", "RG"))
COLOURS = (("R", "red"), ("G", "green"), ("B", "blue"))


@figure("e1-11-points-that-glow", size=(FULL, 2.2), kind="drawing",
        alt="Four places of a picture, white, red, black and yellow, on two screens. Left: a lamp shines behind the whole screen and each point has a gate that is open or "
            "closed. Right: no lamp, each point shines by itself or is off, and at the black place nothing shines.")
def glow(c):
    page(c, FULL, 2.2)
    for x0, gates in ((0.35, True), (7.1, False)):
        words(c, x0 + 3.0, 5.25, "a lamp behind, gates in front" if gates else "each point is a lamp")
        if gates:
            box(c, x0, 1.3, x0 + 6.0, 1.75, fill="#FDE68A", color=LIGHT["warm"])
            words(c, x0 + 3.0, 1.52, "the lamp is on, everywhere", size="footnotesize")
        else:
            box(c, x0, 1.55, x0 + 6.0, 1.75, fill="#A1A1AA")
        for k, (name, on) in enumerate(PLACES):
            for i, (letter, colour) in enumerate(COLOURS):
                x, lit = x0 + 0.12 + 1.5 * k + 0.43 * i, letter in on
                if gates:
                    box(c, x, 2.0, x + 0.38, 2.2, fill="white" if lit else "#27272A", width=0.6)
                    box(c, x, 2.3, x + 0.38, 2.75, fill=tint(LIGHT[colour], 0.4 if lit else 0.75), color=LIGHT[colour], width=0.6)
                else:
                    box(c, x, 1.85, x + 0.38, 2.75, fill=tint(LIGHT[colour], 0.4) if lit else "#E4E4E7", color=LIGHT[colour] if lit else "muted", width=0.6)
                c.text((x + 0.19, 2.52 if gates else 2.3), letter, size="footnotesize")
                if lit:
                    c.arrow((x + 0.19, 2.85), (x + 0.19, 3.95), color=LIGHT[colour], width=1.4)
            words(c, x0 + 0.75 + 1.5 * k, 4.4, name)
    words(c, 3.35, 0.75, "white gate: open, black gate: closed", size="footnotesize")
    words(c, 10.1, 0.75, "grey point: off", size="footnotesize")
