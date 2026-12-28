"""I3, Chapter 1, the opening and Section 1, in the colour of the solid: fig:snd-opening, fig:snd-three-views."""

from _i3 import EDGE, SHORE, SOFT, bold, ce, page, panel, say
from _i3_01 import dish, sandwich, tied
from _i3_complex import draw
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i3-01-opening-orange-crystals", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="On the left a closed glass dish with orange crystals. On the right a sheet of paper with three numbers, 30.0 percent iron, 64.6 percent carbon and "
            "5.4 percent hydrogen, and under them a drawing of iron tied by one line to each of two rings of five.")
def opening(c):
    page(c, FULL, 2.75)
    dish(c, (2.85, 2.95), 2.45, 0.78, 0.95, count=30)
    say(c, 2.85, 1.35, "the solid, 1951")
    say(c, 2.85, 0.92, "a drawing, not a photograph", color="mutedtext", size="small")
    panel(c, 6.0, 0.25, 13.3, 6.75, fill="#FFFEF8")
    for k, (name, share) in enumerate((("iron", "30.0"), ("carbon", "64.6"), ("hydrogen", "5.4"))):
        x = 7.2 + 2.45 * k
        say(c, x, 6.2, name, color="mutedtext")
        say(c, x, 5.68, bold(share + r" \%"), size="large")
    c.segment((6.4, 5.25), (12.9, 5.25), color=SHORE, width=0.8)
    say(c, 9.65, 4.85, ce("FeC10H10"))
    tied(c, (9.65, 2.35), 0.85, letters=False)
    say(c, 9.65, 0.65, "The drawing fits the numbers.", color="mutedtext")


@figure("i3-01-ferrocene-three-views", size=(FULL, 2.0), aspect="auto", kind="three-views",
        alt="Three fields. Orange crystals in a closed dish. A model with an iron atom between two rings of five carbon atoms, each with a hydrogen atom. The "
            "formula of iron with two C5H5.")
def views(c):
    page(c, FULL, 2.0)
    for k, title in enumerate(("what the eye sees", "what the model shows", "what the chemist writes")):
        panel(c, 0.1 + 4.46 * k, 0.1, 4.44 + 4.46 * k, 4.98, title, fill=SOFT if k == 2 else "white")
    dish(c, (2.27, 1.7), 1.75, 0.56, 0.75, seed=11, count=20)
    say(c, 2.27, 0.45, "orange crystals", color="mutedtext", size="small")
    draw(c, (6.73, 2.55), sandwich(turn=0), 14, 16, 0.68)
    say(c, 6.73, 0.45, "iron between two rings", color="mutedtext", size="small")
    say(c, 11.19, 2.75, ce("Fe(C5H5)2"), size="Large", color=EDGE)
    say(c, 11.19, 0.45, "ferrocene", color="mutedtext", size="small")
