"""M3, Chapter 6, fig:jnc-warm. The bands of the blue diode at 2.45 V: a step of about 0.2 eV is left, and warm electrons climb it."""

from _m3_06 import (
    ELECTRON,
    FULL,
    HOLE,
    axis,
    bands,
    dot,
    figure,
    note,
    page,
    say,
    visible,
    wave,
)

COLOURS = "real"


@figure("m3-06-warm-carriers-help", size=(FULL, 3.3), kind="graph",
        alt="Two bands with a wide gap and a small step in the middle. Many blue dots sit at the bottom of the upper band on the left. One has climbed the step of 0.2 electronvolt. On the right it "
            "falls over the whole gap of 2.65 electronvolts into a ring, and a blue wavy arrow leaves.")
def warm(c):
    page(c, FULL, 3.3)
    axis(c, 0.55, 1.2, 7.2)
    ev_cm = 1.25                                                       # cm for 1 eV; the step of 0.2 eV is drawn 0.55 cm high, more than its scale
    x0, x1, y, gap, up = 1.2, 9.4, 2.0, 2.65 * ev_cm, 0.55
    bands(c, x0, x1, y, gap, up, 0.8, depth=0.75)
    mid = (x0 + x1) / 2
    for i in range(9):
        dot(c, x0 + 0.3 + 0.34 * i, y + gap + 0.17, r=0.11)
        dot(c, x1 - 0.3 - 0.34 * i, y + up - 0.17, HOLE, r=0.11)
    c.path([(x0 + 3.2, y + gap + 0.36), (mid - 0.2, y + gap + 0.45), (mid + 0.5, y + gap + up + 0.33), (mid + 1.35, y + gap + up + 0.33)], color=ELECTRON, width=1.4, arrow="->")
    x = mid + 1.62
    dot(c, x, y + gap + up + 0.17, r=0.13)
    c.path([(x, y + gap + up), (x, y + up + 0.02)], color=ELECTRON, width=1.4, arrow="->")
    wave(c, (x + 0.2, y + 2.2), (x1 + 0.5, y + 2.2), visible(467), n=4)
    say(c, x1 + 0.65, y + 2.2, "photon, 2.65 eV", pos="right")
    c.segment((x0, y + gap), (x1 + 0.45, y + gap), color="muted", width=0.6, dash="dotted")
    c.path([(x1 + 0.3, y + gap), (x1 + 0.3, y + gap + up)], color="ink", width=0.9, arrow="<->")
    say(c, x1 + 0.65, y + gap + 0.45, "from the warmth,", "0.2 eV", pos="right")
    c.path([(x0 + 1.6, y), (x0 + 1.6, y + gap)], color="ink", width=0.9, arrow="<->")
    say(c, x0 + 1.75, y + 1.6, "gap 2.65 eV", pos="right")
    say(c, x0 + 1.6, 0.75, "n-type")
    say(c, x1 - 1.6, 0.75, "p-type")
    note(c, 12.9, 0.3, "drawn, step not to scale")
