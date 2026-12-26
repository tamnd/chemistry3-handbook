"""F6, Chapter 6, fig:atw-rule. The rule of 1808 at work: one compound is known, or two are known."""

from _f6_06 import FULL, GREY, INK, SOURCE, W, card, figure, group, page, say


@figure("f6-06-rule-of-simplicity", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two frames. Left, one compound is known, so one and one: water with 1 part of hydrogen and 7 of oxygen, as a pair H "
            "O, and ammonia with 1 part of hydrogen and 5 of azote, as a pair N H. Right, two compounds are known, so two atoms "
            "and three atoms: with 5 parts of carbon go 7 of oxygen in the first gas, as a pair C O, and 14 in the second, as O C O.")
def rule_of_simplicity(c):
    page(c, FULL, 2.75)
    mid = W / 2
    for x0, x1, top, rule in ((0.05, mid - 0.12, "one compound is known", "so one and one"), (mid + 0.12, W - 0.05, "two compounds are known", "so two atoms, and three atoms")):
        card(c, x0, 0.05, x1, 6.9)
        say(c, (x0 + x1) / 2, 6.45, rf"\textbf{{{top}}}", size="normalsize")
        say(c, (x0 + x1) / 2, 5.85, rule, color=GREY)
        c.segment((x0 + 0.2, 5.45), (x1 - 0.2, 5.45), color=GREY, width=0.6)
    for x0, y, atoms, name, line in ((0.05, 4.1, "HO", "water", ("7 parts of oxygen", "to 1 of hydrogen")), (0.05, 1.7, "NH", "ammonia", ("5 parts of azote", "to 1 of hydrogen")),
                                     (mid + 0.12, 4.1, "CO", "carbonic oxide", ("7 parts of oxygen", "to 5 of carbon")), (mid + 0.12, 1.7, "OCO", "carbonic acid", ("14 parts of oxygen", "to 5 of carbon"))):
        group(c, x0 + 1.35, y, list(atoms), 0.38)
        say(c, x0 + 2.9, y + 0.45, [rf"\textbf{{{name}}}", *line], pos="right", color=INK)
    assert 5 + 2 * 7 == 19 and 14 == 2 * 7
    say(c, mid + 0.12 + 3.2, 2.9, "twice as much for the same carbon", color=SOURCE)
