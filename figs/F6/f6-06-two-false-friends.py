"""F6, Chapter 6, fig:atw-false. Cobalt and tellurium: heat and weight of 1819 divided by those of today, and the product."""

from _f6_06 import FULL, GREY, HEAT, INK, NOW, SLIP, SOURCE, TODAY, box, figure, page, say, tint


TODAY_HEAT = {"cobalt": 0.421 / 4.184, "tellurium": 0.202 / 4.184}
PARTS = {k: (HEAT[k][0] / TODAY_HEAT[k], 16 * HEAT[k][1] / NOW[k]) for k in TODAY_HEAT}
assert [round(v, 2) for v in PARTS["cobalt"]] == [1.49, 0.67] and [round(v, 2) for v in PARTS["tellurium"]] == [1.89, 0.51]


@figure("f6-06-two-false-friends", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two groups of three bars over a scale from 0 to 2, where 1 is the value of today. Cobalt: heat 1.49, weight 0.67, "
            "product 0.99. Tellurium: heat 1.89, weight 0.51, product 0.95. A green line stands at 1.")
def two_false_friends(c):
    page(c, FULL, 2.75)
    X = lambda v: 3.9 + 4.55 * v
    for v in (0, 0.5, 1, 1.5, 2):
        c.segment((X(v), 0.95), (X(v), 6.3), color=TODAY if v == 1 else tint(GREY, 0.7), width=2.0 if v == 1 else 0.6)
        say(c, X(v), 0.62, f"{v:g}", color=TODAY if v == 1 else GREY)
    say(c, X(1), 6.6, "today", color=TODAY)
    for k, (name, (heat, weight)) in enumerate(PARTS.items()):
        y = 5.65 - 2.65 * k
        say(c, 0.1, y - 0.75, rf"\textbf{{{name}}}", pos="right", size="normalsize")
        for q, (words, v, ink) in enumerate((("heat", heat, SLIP), ("weight", weight, SLIP), ("product", heat * weight, SOURCE))):
            z = y - 0.75 * q
            say(c, X(0) - 0.15, z, words, pos="left")
            box(c, X(0), z - 0.25, X(v), z + 0.25, tint(ink, 0.55), ink, 1.0)
            say(c, X(v) - 0.12, z, rf"\textbf{{{v:.2f}}}", pos="left", color=INK)
    say(c, X(1), 0.2, "number of 1819, divided by that of today", color=GREY)
