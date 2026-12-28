"""P9, Are you ready, fig:p9-week-plan. A term of fourteen weeks with one chapter in each."""

from _p9_00 import FULL, figure, page, table

H = 2.85
WEEKS = (("1", "six lamps in two rows", "What does one photon bring, and to whom?"), ("2", "the two missing columns", "Of a hundred photons, how many did it?"),
         ("3", "fold a spectrum", "Why is the glow redder than the light?"), ("4", "three squares, two lifetimes", "Why does a forbidden thing last?"),
         ("5", "read two reports", "Which reference stands behind this yield?"), ("6", "three lines, thirteen points", "Collision or pair, and who says so?"),
         ("7", "the overlap by hand", "What does half of the jumps tell me?"), ("8", "slide the ladder", "What is new in an excited molecule?"),
         ("9", "a switch in numbers", "Why is it over in 200 femtoseconds?"), ("10", "how much is left?", "Who pays for the cut, and is it enough?"),
         ("11", "five heats, two rings", "Which way do the ends turn, and why?"), ("12", "a rate by hand", "Which colour does the work up there?"),
         ("13", "photons on a spot", "Where does the image wait?"), ("14", "write the bill", "Of a hundred parts, how many stay?"))
assert [w[0] for w in WEEKS] == [str(n) for n in range(1, 15)]


@figure("p9-00-week-plan", size=(FULL, H), aspect="auto", kind="map",
        alt="A table with fourteen weeks, one chapter in each, with the lab with data of the week and a question to say aloud. " + " ".join(f"Week {n}: {lab}; {ask}" for n, lab, ask in WEEKS))
def draw(c):
    page(c, FULL, H)
    table(c, (0.2, 2.7, 7.0), 6.9, ("week, chapter", "with data", "say it aloud on the last day"), WEEKS, step=0.455)
