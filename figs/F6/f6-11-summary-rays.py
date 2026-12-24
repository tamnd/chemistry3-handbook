"""F6, Chapter 11, fig:irb-summary. Four times the same road: a number, a question, a second instrument, a result."""

from _f6_11 import FULL, GREY, INK, SLIP, SOURCE, arrow, bold, box, figure, page, say, tint

ROWS = (("salt", ["the ice sinks", "twice as far"], ["is it in", "pieces?"], ["the current", "says the same"], ["ions"], 1),
        ("radium", ["the rays are", "too strong"], ["is a new element", "in it?"], ["the balance", "says 225"], ["a place in", "the table"], 1),
        ("place 43", ["a weak line", "on a plate"], ["is a new element", "in it?"], ["nobody sees", "it again"], ["masurium", "goes"], 0),
        ("lead", ["206.40 in place", "of 207.15"], ["is it only", "dirt?"], ["the spectrum", "says no"], ["isotopes"], 1))


@figure("f6-11-summary-rays", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Four rows with four boxes each. Salt: the ice sinks twice as far; is it in pieces; the current says the same; ions. Radium: the rays are too strong; is a new element in it; the balance says 225; a place in the table. Place 43: a weak line on a plate; is a new element in it; nobody sees it again; masurium goes. "
            "Lead: 206.40 in place of 207.15; is it only dirt; the spectrum says no; isotopes.")
def summary(c):
    page(c, FULL, 2.95)
    xs = (1.75, 4.75, 7.75, 10.75)
    for x, w in zip(xs, ("does not fit", "the question", "the second leg", "what stays")):
        say(c, x + 1.3, 7.2, bold(w), color=GREY)
    for k, (name, *cells, good) in enumerate(ROWS):
        y = 6.2 - 1.68 * k
        say(c, 0.05, y, bold(name), pos="right")
        for j, (x, words) in enumerate(zip(xs, cells)):
            col = GREY if j < 2 else SOURCE if good else SLIP
            box(c, x, y - 0.62, x + 2.6, y + 0.62, col, "white" if j < 2 else tint(col, 0.9), 1.0)
            say(c, x + 1.3, y + (0.21 if len(words) == 2 else 0), words)
            if j:
                arrow(c, (x - 0.36, y), (x - 0.04, y), GREY, 1.2)
