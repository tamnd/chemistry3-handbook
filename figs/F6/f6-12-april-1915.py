"""F6, Chapter 12, fig:brd-april-line. Names and days from September 1914 to May 1915."""

from _f6_12 import ARMY, FULL, GREY, SLIP, SOURCE, box, card, figure, page, say, tint

MONTHS = ("Sept", "Oct", "Nov", "Dec", "Jan", "Feb", "March", "April", "May")
X0, STEP = 0.35, 1.42
at = lambda month, day=1: X0 + STEP * (month + (day - 1) / 30.5)         # month 0 is September 1914


@figure("f6-12-april-1915", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="A line of time from September 1914 to May 1915. Above it: September, Bauer proposes and Falkenhayn sets up a committee; winter, Haber proposes, Deimling and Ilse agree; 22 April, the attack. "
            "Below it: 24 December, a letter of Tamaru; 15 January, a letter of Clara Haber; 24 April, Binding writes in his diary; 18 May, Kitchener speaks in the House of Lords.")
def april(c):
    page(c, FULL, 2.9)
    y = 3.55
    c.path([(X0, y), (13.4, y)], color=GREY, width=1.2, arrow="->")
    for m, name in enumerate(MONTHS):
        c.segment((at(m), y - 0.1), (at(m), y + 0.1), color=GREY, width=1.0)
        say(c, at(m + 0.27), y - 0.27, name, color=GREY)
    say(c, X0, y - 0.72, "1914", pos="right", color=GREY)
    say(c, at(4) - 0.05, y - 0.72, "1915", pos="right", color=GREY)
    box(c, at(3), y + 0.12, at(6), y + 0.34, SLIP, tint(SLIP, 0.6), 0.9, r=0.05)
    for x, line, lines, colour, wide in ((1.85, at(0, 15), ["September 1914", "Bauer proposes;", "Falkenhayn sets up", "a committee"], SLIP, 3.4), (6.75, at(4.5), ["in the winter", "Haber proposes;", "Deimling and Ilse", "agree"], SLIP, 3.2),
                                          (11.5, at(7, 22), ["22 April 1915", "the attack"], ARMY, 2.7)):
        low, _ = card(c, x, 5.95 if len(lines) == 4 else 5.5, wide, lines, colour)
        c.segment((x, low), (line, y + (0.34 if x == 6.75 else 0.0)), color=colour, width=1.1)
    for x, line, lines, colour, wide in ((3.6, at(3, 24), ["24 December", "Tamaru writes", "a letter"], SOURCE, 2.5), (6.8, at(4, 15), ["15 January", "Clara Haber", "answers"], SOURCE, 2.4), (9.35, at(7, 24), ["24 April", "Binding writes", "in his diary"], SOURCE, 2.5),
                                          (12.05, at(8, 18), ["18 May", "Kitchener, in the", "House of Lords"], SOURCE, 2.7)):
        _, high = card(c, x, 0.95, wide, lines, colour)
        c.path([(x, high), (line, y - 0.45), (line, y)], color=colour, width=1.0)
    for t, colour in ((at(0, 15), SLIP), (at(7, 22), ARMY), (at(3, 24), SOURCE), (at(4, 15), SOURCE), (at(7, 24) + 0.05, SOURCE), (at(8, 18), SOURCE)):
        c.circle((t, y), 0.09, n=30, color=colour, fill=colour, width=0.5)
