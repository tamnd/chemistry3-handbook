"""F6, Chapter 13, fig:nmt-forbids. Four tests, and what the clump and the chain must answer to each of them."""

from _f6_13 import FULL, GREY, SOFT, TODAY, bold, box, figure, page, say, table, tint

ROWS = (["the test", "a clump must", "a chain must", "does it decide?"],
        [["Is the solution", "thick and sticky?"], "be sticky", "be sticky", "no"],
        [["Another solvent,", "or some warmth"], ["fall apart into", "small molecules"], "stay large", "yes"],
        [["Take the weak", "force away"], ["fall apart into", "small molecules"], "stay large", "yes"],
        [["X-rays: how large is", "the box that repeats?"], "show a small box", "show a small box", "no"])


@figure("f6-13-what-each-forbids", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="A table with four tests. A thick solution: both must show it, so it does not decide. Another solvent or warmth: the clump falls apart, the chain stays large, so it decides. Take the weak force away: the same, it decides. "
            "The box that X-rays show: both have a small one, so it does not decide.")
def forbids(c):
    page(c, FULL, 2.45)
    mids = table(c, 0.1, 6.1, (4.1, 3.4, 3.1, 2.65), [r[:3] + [r[3] if k == 0 else ""] for k, r in enumerate(ROWS)], [0.75, 1.3, 1.3, 1.3, 1.3])
    for y, r in zip(mids[1:], ROWS[1:], strict=True):
        yes = r[3] == "yes"
        box(c, 10.85, y - 0.32, 12.75, y + 0.32, TODAY if yes else GREY, tint(TODAY, 0.85) if yes else "white", 1.4 if yes else 0.8, "solid" if yes else "dashed")
        say(c, 11.8, y, bold("yes") if yes else "no", color=TODAY if yes else GREY, size="small")
    for x in (4.15, 7.55, 10.65):
        c.segment((x, 0.15), (x, 6.1), color=SOFT, width=0.7)
