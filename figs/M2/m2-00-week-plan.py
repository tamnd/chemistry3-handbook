"""M2, Are you ready, fig:m2-week-plan. A term of fourteen weeks with one chapter in each."""

from _m2_00 import FULL, figure, page, table

H = 2.75
WEEKS = (("1", "ten densities", "Can one hold a unit cell in the hand?"), ("2", "a stair from a strip", "Why has no crystal a fivefold axis?"),
         ("3", "long letters", "Why are two stacks equally full?"), ("4", "radii or not", "What is a structure without its ions?"),
         ("5", "three lines on thin paper", "Why is a line missing?"), ("6", "one half goes aside", "Why does salt split flat?"),
         ("7", "levels on a circle", "What happens to levels in a crowd?"), ("8", "the gap from heat", "Why does warmth help silicon conduct?"),
         ("9", "dirt or heat", "Why is no crystal perfect?"), ("10", "weigh the model", "How can iron be 0.95?"),
         ("11", "two slopes", "How does an ion get through a solid?"), ("12", "two blocks of cards", "Why is it so slow?"),
         ("13", "will it be a perovskite?", "What may an octahedron do?"), ("14", "salt and rust on one page", "Did the museum make a mistake?"))
assert [w[0] for w in WEEKS] == [str(n) for n in range(1, 15)]


@figure("m2-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with fourteen weeks, one chapter in each, with the lab on paper or with data of the week and a question to say aloud. " + " ".join(f"Week {n}: {lab}; {ask}" for n, lab, ask in WEEKS))
def draw(c):
    page(c, FULL, H)
    table(c, (0.2, 2.9, 7.4), 6.65, ("week, chapter", "paper or data", "say it aloud on the last day"), WEEKS, step=0.445)
