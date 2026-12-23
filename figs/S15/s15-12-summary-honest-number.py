"""S15, Chapter 12, fig:sig-summary-honest-number. Three questions for each number."""

from _s15 import GREY, MARK, ideas, page
from _s15_12 import SAID, SEEN

from chb.figlib import FULL, figure


@figure("s15-12-summary-honest-number", size=(FULL, 2.3), kind="map",
        alt=("A box with the word number in the middle on top. Three arrows go to three boxes. How many digits, the weakest number decides. "
             "How wide, half a step to each side. Can it be, one digit and a power of ten. From them arrows go to what they are good for: "
             "write it down, compare two bands and find the longest bar, find a wrong key."))
def draw(c):
    page(c, FULL, 2.3)
    ideas(c, {"n": (6.73, 5.2, 4.2, 0.75, "a number, 2.6 g", MARK),
              "a": (2.25, 3.3, 4.1, 1.35, ["How many digits?", "The weakest decides."], SAID), "b": (6.73, 3.3, 4.1, 1.35, ["How wide?", "Half a step each way."], SEEN),
              "c": (11.2, 3.3, 4.1, 1.35, ["Can it be?", "One digit and a power."], GREY),
              "d": (2.25, 0.9, 4.1, 1.35, ["Write it down,", "and no more."]), "e": (6.73, 0.9, 4.1, 1.35, ["Compare two bands.", "Find the longest bar."]),
              "f": (11.2, 0.9, 4.1, 1.35, ["Find the wrong key", "in ten seconds."])},
          [("n", "a"), ("n", "b"), ("n", "c"), ("a", "d"), ("b", "e"), ("c", "f")])
