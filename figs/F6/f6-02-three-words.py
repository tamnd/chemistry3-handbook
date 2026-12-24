"""F6, Chapter 2, fig:alc-three-words. Alchemy, chymistry and chemistry on a line of time, with a source for each."""

from _f6_02 import FULL, GREY, SOURCE, TODAY, W, figure, flames, page, say, span, when


@figure("f6-02-three-words", size=(FULL, 2.65), aspect="auto", kind="story",
        alt="A line of time from 1100 to 2000. A bar for alchemy starts with a Latin translation of the twelfth century. A bar for chymistry has the title page of Boyle in 1661. A bar for chemistry goes on until today. "
            "Alchemy and chymistry overlap. Under the line one long room with a furnace and flasks stays the same.")
def words(c):
    page(c, FULL, 2.65)
    at = when(c, 0.7, W - 0.7, 2.35, 1100, 2000, (1100, 1300, 1500, 1700, 1900))
    for a, b, y, colour, name in ((1144, 1720, 5.0, SOURCE, "alchemy"), (1580, 1740, 4.25, "#7C3AED", ""), (1720, 1990, 3.5, TODAY, "chemistry")):
        span(c, at(a), at(b), y, colour, 0.5, known=False)
        if name:
            say(c, (at(a) + at(b)) / 2, y, name, color=colour)
    say(c, at(1570), 4.25, "chymistry", pos="left", color="#7C3AED")
    for year, y, colour in ((1144, 5.0, SOURCE), (1661, 4.25, "#7C3AED"), (1990, 3.5, TODAY)):
        c.circle((at(year), y), 0.1, color=colour, fill=colour, width=0.4)
    say(c, at(1144) - 0.1, 5.65, "a foreword in Latin, 1144 or 1182", pos="right", color=SOURCE)
    c.segment((at(1661), 4.35), (at(1661), 5.55), color="#7C3AED", width=0.8)
    say(c, at(1661) - 0.6, 5.85, "Boyle's title page, 1661: two of the words", pos="right", color="#7C3AED")
    say(c, W - 0.7, 4.05, "our school books", pos="left", color=TODAY)
    c.polygon([(0.7, 0.15), (W - 0.7, 0.15), (W - 0.7, 1.35), (0.7, 1.35)], color=GREY, fill="#F8F1E4", width=1.0)
    for k in range(4):
        x = 1.6 + 3.1 * k
        c.polygon([(x - 0.4, 0.15), (x + 0.4, 0.15), (x + 0.3, 0.75), (x - 0.3, 0.75)], color="#A65F46", fill="#E4CFC8", width=0.8)
        flames(c, x - 0.18, x + 0.18, 0.15, 0.3, 2)
        c.circle((x, 0.98), 0.24, color="#475569", fill="white", width=0.8)
        c.segment((x + 0.2, 1.08), (x + 0.8, 0.6), color="#475569", width=1.4)
        c.circle((x + 0.9, 0.42), 0.2, color="#475569", fill="white", width=0.8)
