"""F6, Chapter 13, fig:nmt-ray. The two Services as Ray describes them, and what he put up beside them."""

from _f6_13 import FULL, GREY, SLIP, SOURCE, bold, box, figure, page, person, rect, say, tint


@figure("f6-13-two-services", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Left two columns for the two Services. The one for the British is nearly twice as high as the one for the Indians; the words are: the pay is nearly double, page 80. Between them stands a dashed wall. Right three cards: medicines in "
            "his own rented house; the Bengal Chemical and Pharmaceutical Works, 2000 hands in 1932; a school of chemists.")
def services(c):
    page(c, FULL, 2.7)
    for x, h, name, col in ((1.35, 3.8, ["the Service", "for the British"], GREY), (4.45, 2.05, ["the Service", "for the Indians"], SLIP)):
        rect(c, x - 0.75, 1.35, x + 0.75, 1.35 + h, col, tint(col, 0.75), 1.0)
        person(c, x, 1.35 + h, col, 0.95)
        say(c, x, 0.95, name, color=col)
        say(c, x, 1.35 + h / 2, "pay")
    c.segment((2.9, 1.35), (2.9, 6.1), color=GREY, width=1.6, dash="dashed")
    say(c, 2.9, 6.5, "``nearly double'', page 80", color=SOURCE)
    c.arrow((5.75, 3.4), (7.0, 3.4), color=GREY, width=2.2)
    say(c, 10.35, 6.5, bold("what he put up beside it"), size="small")
    for k, (a, b) in enumerate((("medicines, made in", "his own rented house"), ("Bengal Chemical and Pharmaceutical", "Works: ``2000 hands'' in 1932, page 111"), ("a room at a college that", "becomes a school of chemists"))):
        y = 4.55 - 1.75 * k
        box(c, 7.35, y, 13.35, y + 1.4, SOURCE, tint(SOURCE, 0.94), 1.0)
        say(c, 10.35, y + 0.91, [a, b])
