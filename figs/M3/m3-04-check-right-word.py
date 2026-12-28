"""M3, Chapter 4, section 3. Five sentences with a gap, for a check question."""

# names
from _m3 import LINE, PULL, page, words

from chb.figlib import FULL, figure, tint
# end

H = 2.4


@figure("m3-04-check-right-word", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four words at the top, strong, stiff, tough and hard, and five sentences with a gap. 1: The shelf hardly bends under the books. It is. 2: The key leaves a scratch in the spoon. It is. 3: The thin wire holds a heavy lamp. It is. 4: The bucket got a dent from the stone, and no crack. It is. 5: The plate carried a full pan for years and broke when a fork fell on it. It is not.")
def gap(c):
    page(c, FULL, H)
    for k, w in enumerate(("strong", "stiff", "tough", "hard")):
        x = 3.0 + 2.5 * k
        c.rounded_rect(x - 0.95, 5.2, x + 0.95, 5.8, 0.1, color=PULL, width=1.0, fill=tint(PULL, 0.88))
        words(c, x, 5.5, str(w))
    rows = ("The shelf hardly bends under the books. It is", "The key leaves a scratch in the spoon. It is", "The thin wire holds a heavy lamp. It is",
            "The bucket got a dent from the stone, and no crack. It is", "The plate carried a full pan for years and broke when a fork fell on it. It is not")
    for k, t in enumerate(rows):
        y = 4.55 - 0.88 * k
        words(c, 0.4, y, rf"\textbf{{{k + 1}}}", pos="right", gap=0)
        words(c, 0.9, y, t, pos="right", gap=0)
        c.segment((11.6, y - 0.2), (13.2, y - 0.2), color=LINE, width=1.0)
        if k:
            c.segment((0.3, y + 0.44), (13.35, y + 0.44), color="light", width=0.7)
