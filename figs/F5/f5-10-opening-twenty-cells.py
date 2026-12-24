"""F5, Chapter 10, the opening: twenty cells after one half-life, and none of them asks the law for its number."""

from _f5_10 import CHOSEN, Dice, copy, page, says, steps

from chb.figlib import FULL, figure


@figure("f5-10-opening-twenty-cells", size=(FULL, 3.5), kind="drawing",
        alt="Twenty rows with thirty dots each, one row for one cell. A filled dot is a copy that is left after one half-life, and an open ring is "
            "a copy that has gone. The number behind each row counts the filled dots: 15, 16, 10, 19, 15, 13, 16, 16, 17, 12, 17, 17, 13, 22, 14, "
            "15, 14, 9, 16, 16. Only three rows have 15, and an arrow marks them.")
def opening(c):
    page(c, FULL, 3.5)
    dice, counts = Dice(10), []
    for i in range(20):
        y = 8.15 - 0.385 * i
        left = [dice.next() >= 0.5 for _ in range(30)]
        counts.append(sum(left))
        for j, here in enumerate(left):
            copy(c, 1.75 + 0.3 * j, y, here, r=0.105)
        says(c, 0.35, y, f"cell {i + 1}")
        says(c, 10.75, y, str(counts[-1]), color=CHOSEN if counts[-1] == 15 else "ink")
        if counts[-1] == 15:
            c.arrow((12.3, y), (11.4, y), color=CHOSEN, width=1.1)
            says(c, 12.4, y, "15", color=CHOSEN)
    says(c, 9.95, 8.58, "copies left")
    again = Dice(10)
    assert counts == [steps(30, 1, 0.5, again)[1] for _ in range(20)] == [15, 16, 10, 19, 15, 13, 16, 16, 17, 12, 17, 17, 13, 22, 14, 15, 14, 9, 16, 16]
