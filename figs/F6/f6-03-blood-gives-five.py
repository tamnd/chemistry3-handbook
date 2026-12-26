"""F6, Chapter 3, fig:scp-blood. How many things come out of the fire: gold none, many woods three or four, blood five (pages 33 and 34)."""

from _f6_03 import FULL, GREY, W, arrow, canvas, card, figure, say, tint

ROWS = (("gold", "#D4A017", "0", ()), ("many woods", "#7C5A3A", "3 or 4", ("smoke", "water", "flame", "ash")),
        ("blood", "#A3283A", "5", ("phlegm", "spirit", "oil", "salt", "earth")))


@figure("f6-03-blood-gives-five", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three rows. Gold goes into the fire and gives nothing: zero. Many woods give three or four things, for example smoke, water, flame and ash. Blood gives five: phlegm, spirit, oil, salt and earth.")
def counts(c):
    canvas(c, FULL, 1.75)
    for k, (name, colour, count, parts) in enumerate(ROWS):
        y = 3.7 - 1.45 * k
        c.rounded_rect(0.1, y - 0.5, 2.3, y + 0.5, 0.12, color=colour, fill=tint(colour, 0.75), width=1.1)
        say(c, 1.2, y, r"\textbf{" + name + "}")
        arrow(c, (2.45, y), (3.25, y))
        say(c, 4.0, y, r"\textbf{" + count + "}", size="")
        for j in range(5):
            x0 = 5.0 + 1.69 * j
            if j < len(parts):
                card(c, x0, y - 0.38, x0 + 1.55, y + 0.38, colour, 0.88)
                say(c, x0 + 0.775, y, parts[j])
        if not parts:
            say(c, 5.0, y, "It comes out as it went in.", pos="right", color=GREY)
    assert 5.0 + 1.69 * 4 + 1.55 < W
