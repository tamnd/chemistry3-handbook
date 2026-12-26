"""F6, Chapter 14, fig:wim-doors. The four doors from the work to the schoolbook, with fewer people behind each."""

from _f6_14 import DOORS, FULL, GREY, SOURCE, door, figure, page, person, say

ASK = (["who lets you", "into the room?"], ["who puts your", "name on it?"], ["who copies", "the name?"], ["who picks", "one name?"])


@figure("f6-14-four-doors", size=(FULL, 1.8), aspect="auto", kind="story",
        alt="Four doors in a row: work, print, citation, schoolbook. Before the first door stand five people, then three, then two, and one before the last. Under each door stands a question: who lets you into the room, who puts your name on it, who copies the name, who picks one name.")
def doors(c):
    page(c, FULL, 1.8)
    for k, (name, words) in enumerate(zip(DOORS, ASK, strict=True)):
        x = 2.5 + 3.35 * k
        door(c, x, 1.35, 1.2, 2.3, ajar=0.75, sign=name)
        n = (5, 3, 2, 1)[k]
        for j in range(n):
            person(c, x - 1.0 - 0.36 * (j % 3) - 0.18 * (j // 3), 1.35 + 0.62 * (j // 3), SOURCE if j == 0 else GREY, 0.5)
        say(c, x, 0.75, words, color=GREY)
