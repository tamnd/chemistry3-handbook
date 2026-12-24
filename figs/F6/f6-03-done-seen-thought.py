"""F6, Chapter 3, fig:scp-done-seen. The report of the gardener on the earth of the pumpkin, page 108, sorted into three kinds."""

from _f6_03 import FULL, KINDS, W, canvas, figure, key, letter, page

LINES = (("D", "I have Weighed the Pompion with the Stalk and Leaves,"), ("S", "all which Weighed three pound wanting a quarter;"),
         ("D", "Then I took the Earth, baked it as formerly,"), ("S", "and found it just as much as I did at First,"),
         ("T", "which made me think I had not dry'd it Sufficiently:"), ("D", "then I put it into the Oven twice More, after the Bread was Drawn,"),
         ("D", "and Weighed it the Second time,"), ("S", "but found it Shrink little or nothing."))


@figure("f6-03-done-seen-thought", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="An old page with eight typed lines of the gardener. Each line has a colour and a letter: D for done, S for seen, T for thought. Four lines are done, three are seen, and only one is thought: "
            "which made me think I had not dried it sufficiently.")
def sorted_page(c):
    canvas(c, FULL, 2.5)
    at = page(c, 1.0, 0.75, W - 0.1, 6.25, [words for _, words in LINES], "Boyle, page 108: a letter of his gardener",
              [(k, KINDS[kind][0]) for k, (kind, _) in enumerate(LINES, 1)], lead=0.53)
    for k, (kind, _) in enumerate(LINES, 1):
        letter(c, 0.5, at[k], kind)
    key(c, 3.6, 0.3)
