"""S15, Chapter 8, fig:yld-summary-promise. The chapter in one map: the start, the promise, what is made and the rest."""

from _s15 import GREY, MARK, ideas, page
from _s15_08 import MADE, OTHER

from chb.figlib import FULL, figure


@figure("s15-08-summary-promise", size=(FULL, 1.95), kind="map",
        alt="A map. From the start one arrow, atom economy, goes to the promise, and another goes to what has to leave, such as a gas. From the promise one arrow, yield, goes to what is made, on the scale. Another goes to the rest: on the things, in the water, not reacted, something else.")
def f(c):
    page(c, FULL, 1.95)
    ideas(c, {"start": (1.5, 2.5, 2.4, 1.3, ["the start:", "all reagents"], GREY), "promise": (6.2, 3.7, 2.7, 1.3, ["the promise:", "theoretical yield"], MARK),
              "leaves": (6.2, 1.2, 2.7, 1.3, ["has to leave,", "such as a gas"], OTHER), "made": (11.5, 3.95, 3.1, 1.2, ["made:", "on the scale"], MADE),
              "rest": (11.5, 1.45, 3.4, 2.1, ["the rest:", "on the things, in the", "water, not reacted,", "something else"], GREY)},
          [("start", "promise"), ("start", "leaves"), ("promise", "made", "yield", 1), ("promise", "rest")])
    c.text((3.45, 3.6), "atom economy", color="mutedtext")
