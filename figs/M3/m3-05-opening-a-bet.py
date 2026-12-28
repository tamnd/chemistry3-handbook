"""M3, Chapter 5, fig:idx-opening. Two friends with two rods, and between them the job: a pole on two supports with a load in the middle."""

from _propmap import FULL, LOAD, MAIN, METAL, WOOD, card, figure, page, pole, say, tint


def friend(c, x, y, ink, side):
    """A person as a head and a coat, with one arm to the given side."""
    c.circle((x, y + 1.95), 0.36, color="ink", width=1.0, fill="white", layer=MAIN)
    c.polygon([(x - 0.28, y + 1.5), (x + 0.28, y + 1.5), (x + 0.62, y), (x - 0.62, y)], color="ink", width=1.0, fill=tint(ink, 0.6), layer=MAIN)
    c.path([(x + 0.25 * side, y + 1.35), (x + 0.75 * side, y + 0.85), (x + 1.15 * side, y + 1.2)], color="ink", width=2.0)


@figure("m3-05-opening-a-bet", size=(FULL, 2.7), kind="drawing",
        alt="Left, a friend holds up a thin grey rod: steel, the stiffest metal of the list, 200 gigapascals. Right, a friend holds up a thicker blue stick: pine, 9.2 gigapascals. Between them the job: "
            "a pole on two supports 50 centimetres apart with a load of 100 newtons in the middle that may bend it by 10 millimetres.")
def bet(c):
    page(c, FULL, 2.7)
    friend(c, 1.5, 0.9, METAL, 1)
    friend(c, 11.96, 0.9, WOOD, -1)
    c.segment((2.65, 1.3), (2.65, 4.2), color="ink", width=4.4)
    c.segment((2.65, 1.33), (2.65, 4.17), color=tint(METAL, 0.45), width=3.0)
    c.segment((10.81, 1.3), (10.81, 4.2), color="ink", width=8.8)
    c.segment((10.81, 1.33), (10.81, 4.17), color=tint(WOOD, 0.55), width=7.4)
    say(c, 1.9, 6.1, "steel, the stiffest", "metal on the list:", "200 GPa")
    say(c, 11.5, 6.1, "a stick of pine:", "9.2 GPa")
    card(c, 3.7, 0.4, 9.76, 6.4, r=0.2)
    say(c, 6.73, 5.95, "the job")
    pole(c, 4.3, 9.16, 3.3, sag=0.45, thick=0.16, ink="#6B7280", word="100 N", push=1.5)
    c.segment((4.3, 3.3), (9.16, 3.3), color="mutedtext", width=0.7, dash="dashed")
    c.path([(4.45, 2.3), (9.01, 2.3)], color="ink", width=0.9, arrow="<->")
    say(c, 6.73, 1.98, "50 cm")
    say(c, 6.73, 1.3, "bends by 10 mm at most", color=LOAD)
    say(c, 6.73, 0.78, "Whose pole is lighter?")
