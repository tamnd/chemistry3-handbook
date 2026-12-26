"""F6, Chapter 12, fig:brd-numbers. Four numbers for one evening, and what each of them counts."""

from _f6_12 import FULL, GREY, figure, grid, page


@figure("f6-12-numbers-of-the-dead", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table with four lines. 5000 dead: reports of the Allies in the war; they wanted the world to be angry; too high. At least 1000 dead: a book of historians of 2017. Hundreds, if not thousands: a historian in 2017. "
            "926 killed, wounded or missing: the 73rd regiment, its own men, by a list of names.")
def dead(c):
    page(c, FULL, 2.45)
    grid(c, (0.05, 3.5, 6.75, 10.0, 13.4), 6.15, (0.7, 1.3, 1.3, 1.3, 1.3), [
        ["the number", "who gives it", "what is counted", "who had a use for it?"],
        ["5000", ["reports of the", "Allies, in the war"], "the dead", ["those attacked: the", "world shall be angry"]],
        ["at least 1000", ["historians, in", "a book of 2017"], "the dead", ("nobody in the war", GREY)],
        [["hundreds,", "if not thousands"], ["a historian,", "in 2017"], "the dead", ("nobody in the war", GREY)],
        ["926", ["the 73rd regiment,", "of its own men"], ["killed, wounded", "or missing"], ["the regiment: whom", "do we look for?"]],
    ])
