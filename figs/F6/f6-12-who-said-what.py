"""F6, Chapter 12, fig:brd-who-said. Nine persons and one committee, with a day and one word."""

from _f6_12 import FULL, GREY, SLIP, SOURCE, figure, grid, page

WHO = (("Bauer, officer", "September 1914", "proposed, probably", SLIP), ("Falkenhayn, chief of staff", "winter 1914 to 1915", "doubted, and agreed", SLIP), ("Haber, chemist", "winter 1914 to 1915", "proposed", SLIP), ("Deimling, general", "before April 1915", "agreed", SLIP),
       ("Binding, officer", "24 April 1915", "disliked it", GREY), ("French, British commander", "1915", "protested", SOURCE), ("Kitchener, British minister", "18 May 1915", "protested", SOURCE), ("Phillipson, lawyer", "1915", "protested", SOURCE),
       ("Staudinger, chemist", "1917 and 1919", "protested", SOURCE), ("Red Cross, committee", "6 February 1918", "protested", SOURCE))


@figure("f6-12-who-said-what", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table of who, when and one word. Bauer, September 1914, proposed, probably. Falkenhayn, winter, doubted and agreed. Haber, winter, proposed. Deimling, before April 1915, agreed. Binding, 24 April 1915, disliked it. "
            "French, 1915, Kitchener, 18 May 1915, Phillipson, 1915, Staudinger, 1917 and 1919, and the Red Cross, 6 February 1918: protested.")
def said(c):
    page(c, FULL, 2.45)
    grid(c, (0.05, 5.2, 9.1, 13.4), 6.17, 0.555, [["who", "when", "one word"], *[[who, day, (word, ink)] for who, day, word, ink in WHO]])
