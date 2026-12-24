"""F6, Chapter 1, fig:fcm-where. Five places of the chapter with their dates.

Mijiaya: about 5,000 years ago (Wang and others 2016). Timna: 11th and 10th century BCE (Cavanagh and others 2022). Kodumanal: the place is
dated from about 300 BCE to 300 CE (Sasisekaran and Raghunatha Rao 2001). Zawar: zinc from about the 12th century CE (Kharakwal). Niari Basin: middle of the
15th to middle of the 17th century CE (Cordivari 2022). The outline of the land is data/F4/land-outline."""

from _f6_01 import FULL, GREY, SOURCE, figure, land, page, say, span, when

PLACES = ((1, "Mijiaya, a drink", (109.1, 34.3), -3200, -2800, False), (2, "Timna, copper", (34.95, 29.8), -1100, -900, True),
          (3, "Kodumanal, steel", (77.5, 11.1), -300, 300, True), (4, "Zawar, zinc", (73.7, 24.35), 1100, 1800, False),
          (5, "Niari Basin, copper", (13.5, -4.2), 1450, 1650, True))


def number(c, x, y, k, colour=SOURCE):
    c.circle((x, y), 0.22, color=colour, fill=colour, width=0.6)
    say(c, x, y, rf"\textbf{{{k}}}", color="white")


@figure("f6-01-where-was-it-done", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="Left a map of Africa and Asia with five numbered dots. Right a line of time from 3500 BCE to 2000 CE with a bar for each. Mijiaya in China about 3000 BCE. Timna 1100 to 900 BCE. "
            "Kodumanal in the south of India 300 BCE to 300 CE. Zawar in the north-west of India from about 1100 CE on. The Niari Basin in the Congo 1450 to 1650 CE.")
def where(c):
    page(c, FULL, 2.6)
    at, h = land(c, 0.1, 0.75, 7.2, window=(-20, 125, -36, 60), stretch=1.12)
    line = when(c, 8.0, 12.9, 0.95, -3500, 2000, ticks=(-3000, -1000, 1000), names={1000: "1000 CE"})
    for k, words, place, a, b, sure in PLACES:
        number(c, *at(*place), k)
        y = 5.85 - 0.94 * (k - 1)
        span(c, line(a), line(b), y - 0.42, colour=SOURCE, h=0.22, known=sure)
        number(c, 8.0, y, k)
        say(c, 8.35, y, words, pos="right")
    say(c, 7.95, 0.2, "dashed: the ends are not sure", pos="right", color=GREY)
