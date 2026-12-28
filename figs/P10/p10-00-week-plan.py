"""P10, Are you ready, fig:p10-week-plan. A term of fourteen weeks with one chapter in each."""

from _p10_00 import FULL, figure, page, table

H = 2.85
WEEKS = (("1", "the first numbers", "How did a drawer show that atoms change?"), ("2", "count the squares", "Why do so few nuclei last?"),
         ("3", "a hundred atoms", "Why does no atom grow old?"), ("4", "is it chance?", "What is a ``not found'' worth?"),
         ("5", "distance and lead", "Why is no wall thick enough?"), ("6", "five headlines", "Which three things does a dose need?"),
         ("7", "a date and its judge", "Why is a date a range?"), ("8", "fish in a pond", "Why does a trace need company?"),
         ("9", "who was first?", "What does a mark show, and what not?"), ("10", "a week of mornings", "Why does the daughter come back?"),
         ("11", "two hundred pieces", "Why are the two pieces unequal?"), ("12", "eight atoms", "What can one atom tell?"),
         ("13", "lines that cross", "Why does the half-life have to fit?"), ("14", "two springs", "Which part of it is older than 1986?"))
assert [w[0] for w in WEEKS] == [str(n) for n in range(1, 15)]


@figure("p10-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with fourteen weeks, one chapter in each, with the lab of the week and a question to say aloud. " + " ".join(f"Week {n}: {lab}; {ask}" for n, lab, ask in WEEKS))
def draw(c):
    page(c, FULL, H)
    table(c, (0.2, 2.7, 6.4), 6.9, ("week, chapter", "lab", "say it aloud on the last day"), WEEKS, step=0.455)
