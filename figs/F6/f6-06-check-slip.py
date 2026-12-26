"""F6, Chapter 6, fig:atw-check-slip. Four lines of an invented table with the weights of 1808; one line has a slip."""

from _f6_06 import GREY, figure, leaf, page, say


H, N, C, O = 1, 5, 5, 7
LINES = (("ammonia", 6, N + H), ("water", 8, H + O), ("carbonic acid", 19, C + 2 * O), ("nitrous gas", 13, N + O))
assert [name for name, printed, own in LINES if printed != own] == ["nitrous gas"]


@figure("f6-06-check-slip", size=(4.5, 1.7), aspect="auto", kind="drawing",
        alt="A page with four typed lines: ammonia 6, water 8, carbonic acid 19, nitrous gas 13. At the foot: an invented page.")
def check_slip(c):
    page(c, 4.5, 1.7)
    at = leaf(c, 1.6, 0.1, 9.8, 4.2, [name for name, _, _ in LINES], source="an invented page", lead=0.65, size="normalsize", indent=0.9)
    for k, (_, printed, _) in enumerate(LINES, 1):
        c.segment((5.5, at[k] - 0.1), (7.6, at[k] - 0.1), color=GREY, width=0.7, dash="dotted")
        say(c, 8.5, at[k], str(printed), pos="left", size="normalsize")
