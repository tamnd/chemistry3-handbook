"""O3, Chapter 1: history of a mark."""

from _o3_01 import page, way, years

from chb.figlib import FULL, figure


@figure("o3-01-history-of-a-mark", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A line of years. 1901: Wegscheider, a ring of reactions. 1925: Lewis, the way back. 1934: Polanyi and Szabo, an ester "
            "and the mark. 1938: Roberts and Urey, making an ester with the mark. 1951: Bender, does the oxygen of the ester trade?")
def history_of_a_mark(c):
    page(c, FULL, 1.85)
    years(c, 0.6, 12.9, 2.35, 1896, 1956, [(1901, ["Wegscheider", "constants of a ring"], 1), (1925, ["Lewis", "the way back"], -1), (1934, ["Polanyi and Szabo", "an ester is cut"], 1), (1938, ["Roberts and Urey", "an ester is made"], -1), (1951, ["Bender", "oxygen is traded"], 1)])
