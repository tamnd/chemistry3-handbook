"""O2, Chapter 11, fig:dzn-butter-yellow. The years of one dye, on a true scale."""

from _o2 import page
from _o2_11 import CENTRE, GREY, OUT, RED, block, bridge, heading, say, tint

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-11-butter-yellow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A line of time from 1860 to 2020 with the skeleton of butter yellow above it. The part from the 1860s to the 1930s has a yellow colour and the words: seventy years in the food, and nobody has tested it. "
            "Marks: 1930s, rats get cancer of the liver; 1939, a congress asks to take such dyes out of food; 2014, found in dried tofu.")
def years(c):
    page(c, FULL, H)
    x = lambda year: 0.7 + (year - 1860) * 12.2 / 162
    r, *_ = bridge(c, 2.9, 5.55, 0.42)
    r.guest(5, "N(CH3)2", side="left")
    c.polygon([(x(1865), 2.75), (x(1933), 2.75), (x(1933), 3.25), (x(1865), 3.25)], color=None, fill="#F6D860")
    heading(c, x(1899), 3.0, "about seventy years in the food")
    c.path([(0.5, 2.7), (13.2, 2.7)], color="ink", width=1.0, arrow="->")
    for year in range(1860, 2021, 20):
        c.segment((x(year), 2.62), (x(year), 2.78), color="ink", width=0.8)
        say(c, x(year), 2.32, str(year), GREY)
    say(c, x(1899), 3.6, "nobody has tested it", OUT)
    for year, top, words, colour, side in ((1933, 5.55, ("1930s: the first test.", "Rats get cancer of the liver"), RED, "right"), (1939, 4.2, ("1939: a congress asks to take", "such dyes out of food"), CENTRE, "right")):
        c.segment((x(year), 2.7), (x(year), top + 0.3), color=colour, width=1.1)
        c.circle((x(year), 2.7), 0.1, color=None, fill=colour)
        say(c, x(year) + 0.18, top + 0.12, words[0], colour, pos="right")
        say(c, x(year) + 0.18, top - 0.33, words[1], colour, pos="right")
    c.segment((x(2014), 2.7), (x(2014), 1.6), color=OUT, width=1.1)
    c.circle((x(2014), 2.7), 0.1, color=None, fill=OUT)
    say(c, 13.1, 1.3, "2014: found in dried tofu", OUT, pos="left")
    block(c, (x(1899), 1.75), (x(1935), 1.75), 0.08, GREY)
    say(c, x(1897), 1.75, "from glass to test", GREY, pos="left")
