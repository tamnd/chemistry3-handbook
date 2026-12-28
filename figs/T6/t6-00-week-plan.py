"""T6, Are you ready, fig:t6-week-plan. A term of thirteen weeks with one chapter in each."""

from _t6 import page
from _t6_00 import TITLES, table

from chb.figlib import FULL, figure

H = 2.65
WEEKS = (("1", "a die for a vessel", "Why does the pot change less than the pipe?"), ("2", "eighteen runs", "When is a law good enough?"),
         ("3", "toast by die", "How do I stop in the middle?"), ("4", "two beds on paper", "Why does a bed go hot and stop?"),
         ("5", "a line on film", "How can one setting have two answers?"), ("6", "which layer was missing?", "Why is a large vessel not a large cup?"),
         ("7", "four tests, one word", "Who stays, and for how long?"), ("8", "one tracer test, start to end", "How wide is my answer?"),
         ("9", "walkers in a pore", "Does all of the grain work?"), ("10", "who is in charge?", "What would I change first?"),
         ("11", "a column of rock", "What do small grains cost?"), ("12", "count the bubbles", "Does stirring still help?"),
         ("13", "a year of a plant", "When do I change the grains?"))
assert [w[0] for w in WEEKS] == [str(n) for n in TITLES]


@figure("t6-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with thirteen weeks, one chapter in each, with the lab on paper or with data of the week and a question to say aloud. " + " ".join(f"Week {n}: {lab}; {ask}" for n, lab, ask in WEEKS))
def draw(c):
    page(c, FULL, H)
    table(c, (0.2, 2.6, 7.0), 6.4, ("week, chapter", "on paper or with data", "say it aloud on the last day"), WEEKS, step=0.445)
