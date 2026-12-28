"""T4, Are you ready, fig:t4-week-plan. A term of fourteen weeks with one chapter in each."""

from _t4_00 import FULL, figure, page, table

H = 2.75
WEEKS = (("1", "which cause survives?", "What turns a finding into an industry?"), ("2", "a tree of paper strips", "Why are plants so large?"),
         ("3", "twenty-four cards", "Where does hydrogen come from?"), ("4", "two sheets, one over the other", "Why hot, if the cold gives more?"),
         ("5", "how many arrive?", "Where does the nitrogen go?"), ("6", "beds on squared paper", "Why is heat a product?"),
         ("7", "a cell for a year", "Why never one of the pair?"), ("8", "what is in the bag?", "What do we do with the hill?"),
         ("9", "few radicals, much work", "Why stop so soon?"), ("10", "count the atoms", "Who keeps the doors shut?"),
         ("11", "boil or freeze?", "What comes along unasked?"), ("12", "chains with a die", "What is a carbon atom for?"),
         ("13", "a town of cards", "The fire or the equation?"), ("14", "ammonia on one page", "Who has the right to know?"))
assert [w[0] for w in WEEKS] == [str(n) for n in range(1, 15)]


@figure("t4-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with fourteen weeks, one chapter in each, with the lab on paper of the week and a question to say aloud. " + " ".join(f"Week {n}: {lab}; {ask}" for n, lab, ask in WEEKS))
def draw(c):
    page(c, FULL, H)
    table(c, (0.2, 2.9, 7.75), 6.65, ("week, chapter", "a lab on paper", "say it aloud on the last day"), WEEKS, step=0.445)
