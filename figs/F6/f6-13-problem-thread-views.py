"""F6, Chapter 13, fig:nmt-problem-thread. A thread in three views, before and after the pull. Two fields are empty."""

from _f6_13 import FULL, GREY, PIECE, SLIP, bold, box, chain, figure, page, rect, say, smooth, tint, wander

WIDTH = 0.95 * FULL


@figure("f6-13-problem-thread-views", size=(WIDTH, 3.0), aspect="auto", kind="story",
        alt="A table with the columns before the pull and after the pull and three rows. What you see: a short thick piece, and a thin piece four times as long. What the chains do: tangled chains, and an empty field. What you write: a piece in "
            "brackets with a small n, and an empty field.")
def views(c):
    page(c, WIDTH, 3.0)
    for k, words in enumerate(("before the pull", "after the pull")):
        say(c, 5.15 + 5.1 * k, 7.2, bold(words))
    for r, words in enumerate((["what you see"], ["what the", "chains do"], ["what you", "write"])):
        y = 4.75 - 2.3 * r
        say(c, 0.1, y + 1.07 + 0.21 * (len(words) - 1), [bold(w) for w in words], pos="right")
        for k in range(2):
            empty = r > 0 and k == 1
            box(c, 2.7 + 5.1 * k, y, 7.6 + 5.1 * k, y + 2.12, SLIP if empty else GREY, "white", 1.1 if empty else 0.8, "dashed" if empty else "solid")
    rect(c, 4.65, 5.41, 5.65, 6.21, PIECE, tint(PIECE, 0.6), 1.2)
    rect(c, 8.25, 5.61, 12.25, 6.01, PIECE, tint(PIECE, 0.6), 1.2)
    for i in range(7):
        chain(c, smooth(wander(120 + i, (2.85, 2.55, 7.45, 4.45), 26, 0.25)), PIECE, 1.5, 0)
    say(c, 5.15, 1.2, r"(piece)$_n$", size="large")
