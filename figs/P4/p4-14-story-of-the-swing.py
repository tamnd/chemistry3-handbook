"""P4, Chapter 14, fig:osc-story. From 1910 to 1973: a time line with five stops."""

from _p4_14 import BACK, FORMED, FORWARD, FULL, GREY, HIDDEN, card, lines, page, tint

from chb.figlib import figure

STOPS = ((1.4, "1910, 1920", GREY, ("Lotka: equations", "that swing", "on paper")),
         (4.07, "1921", FORMED, ("Bray: a swing in", "one liquid. Few", "take it up")),
         (6.74, "1951, 1959", BACK, ("Belousov: twice", "refused, then a", "small journal")),
         (9.41, "1964, 1970", HIDDEN, ("Zhabotinsky:", "the brake, then", "waves in a dish")),
         (12.08, "1972 to 1974", FORWARD, ("Field, Körös and", "Noyes: the steps", "and a model")))


@figure("p4-14-story-of-the-swing", size=(FULL, 1.95), kind="story", aspect="auto",
        alt="A time line with five stops. 1910 and 1920: Lotka writes equations that swing on paper. 1921: Bray sees a swing in one liquid, and few take "
            "it up. 1951 and 1959: Belousov is refused twice and then prints his work in a small journal. 1964 and 1970: Zhabotinsky finds the brake "
            "and then waves in a dish. 1972 to 1974: Field, Körös and Noyes give the steps and a model.")
def story(c):
    page(c, FULL, 1.95)
    y = 3.75
    c.segment((0.15, y), (13.3, y), color="muted", width=1.2)
    for x, year, colour, words in STOPS:
        c.point((x, y), color=colour, r=3.4)
        c.text((x, y + 0.55), year, pos="center", color=colour)
        card(c, x - 1.28, 0.9, x + 1.28, 3.3, tint(colour, 0.3))
        lines(c, x, 2.75, *words, step=0.6, pos="center")
    c.text((13.3, 0.35), "the distances are not to scale", pos="left", gap=0, color="muted")
