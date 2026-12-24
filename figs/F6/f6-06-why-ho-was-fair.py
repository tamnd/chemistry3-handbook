"""F6, Chapter 6, fig:atw-fair. Two columns of facts of 1808: for one and one, and against it."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, W, card, ch, figure, group, page, say


FOR = (["Only one compound of hydrogen", "and oxygen is known."], ["Carbon comes out as 5 in three", "different gases."],
       ["Atoms of one kind push each", "other away."], ["The rule leaves a door open:", "it can be proved wrong."])


@figure("f6-06-why-ho-was-fair", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two columns under the particle HO. Left, speaks for one and one: only one compound of hydrogen and oxygen is known; "
            "carbon comes out as 5 in three different gases; atoms of one kind push each other away; the rule can be proved wrong. "
            "Right, speaks against it, one line only: two volumes of hydrogen go with one volume of oxygen.")
def why_ho_was_fair(c):
    page(c, FULL, 3.0)
    mid = 7.0
    group(c, mid, 6.95, ["H", "O"], 0.42, size="normalsize")
    say(c, 0.1, 6.95, r"\textbf{speaks for} " + ch("HO"), pos="right", color=SOURCE, size="normalsize")
    say(c, W - 0.1, 6.95, r"\textbf{speaks against it}", pos="left", color=SLIP, size="normalsize")
    for k, words in enumerate(FOR):
        y = 5.9 - 1.5 * k
        card(c, 0.05, y - 1.3, mid - 0.25, y, SOURCE)
        say(c, 0.35, y - 0.44, words, pos="right", color=INK)
    card(c, mid + 0.25, 4.6, W - 0.05, 5.9, SLIP)
    say(c, mid + 0.55, 5.46, ["Two volumes of hydrogen go", "with one volume of oxygen."], pos="right", color=INK)
    c.segment((mid, 0.2), (mid, 6.2), color=GREY, width=0.6)
    say(c, (mid + W) / 2 + 0.1, 2.6, ["the only fact that counts", "and does not weigh"], color=GREY)
