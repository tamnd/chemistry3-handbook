"""M3, Are you ready, fig:m3-week-plan. A term of fourteen weeks with one chapter in each."""

from _m3_00 import FULL, figure, page, table

H = 2.75
WEEKS = (("1", "the same name", "What is the job of the thing in my hand?"), ("2", "count on a grid", "Which scale explains this property?"),
         ("3", "which card settles it?", "What can this instrument not say?"), ("4", "eleven bars", "Why is hard glass not strong?"),
         ("5", "a map of your own", "Which size was free?"), ("6", "four diodes", "Who chooses the colour of a lamp?"),
         ("7", "squares with an arrow", "Where does the energy sit?"), ("8", "three loops", "Why does a magnet remember?"),
         ("9", "glass from a table", "Why is snow white?"), ("10", "a handle on paper", "Why does wood not burn my hand?"),
         ("11", "four routes", "Why do two grains join?"), ("12", "between two lines", "When is a bond too good?"),
         ("13", "bars that tired", "How long will it hold?"), ("14", "three parts, three colours", "What did it cost before I had it?"))
assert [w[0] for w in WEEKS] == [str(n) for n in range(1, 15)]


@figure("m3-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with fourteen weeks, one chapter in each, with the lab on paper or with data of the week and a question to say aloud. " + " ".join(f"Week {n}: {lab}; {ask}" for n, lab, ask in WEEKS))
def draw(c):
    page(c, FULL, H)
    table(c, (0.2, 2.9, 7.4), 6.65, ("week, chapter", "paper or data", "say it aloud on the last day"), WEEKS, step=0.445)
