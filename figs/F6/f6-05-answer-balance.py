"""F6, Chapter 5, fig:tpo-answer-drop. The sheet closes with and without the lost drop: what is missing goes to the line of the gas."""

from _f6_05 import GREY, INK, METAL, SLIP, SOURCE, box, figure, page, say, tint


@figure("f6-05-answer-balance", size=(4.77, 1.95), aspect="auto", kind="drawing",
        alt="Two bars of equal length. The upper one, what is true: metal, then a short piece, gas m. The lower one, what the "
            "worker writes: a shorter piece, metal found, then an orange piece d, the lost drop, and the gas m. A bracket over the "
            "last two pieces has the words: his gas, m + d.")
def answer_balance(c):
    page(c, 4.77, 1.95)
    X0, X1, GAS, DROP = 0.2, 11.9, 2.2, 1.3
    for y, words, cut in ((3.35, "What is true", X1 - GAS), (1.0, "What he writes", X1 - GAS - DROP)):
        say(c, X0, y + 0.72, words, pos="right", color=GREY)
        box(c, X0, y - 0.36, cut, y + 0.36, tint(METAL, 0.45), METAL, 1.1)
        box(c, X1 - GAS, y - 0.36, X1, y + 0.36, tint(SOURCE, 0.6), SOURCE, 1.2)
        say(c, X1 - GAS / 2, y, "gas $m$", size="normalsize")
    box(c, X1 - GAS - DROP, 0.64, X1 - GAS, 1.36, tint(SLIP, 0.5), SLIP, 1.2)
    say(c, X1 - GAS - DROP / 2, 1.0, "drop $d$")
    say(c, (X0 + X1 - GAS) / 2, 3.35, "metal", size="normalsize")
    say(c, (X0 + X1 - GAS - DROP) / 2, 1.0, "metal that he found", size="normalsize")
    c.path([(X1 - GAS - DROP, 1.5), (X1 - GAS - DROP, 1.62), (X1, 1.62), (X1, 1.5)], color=INK, width=0.9)
    say(c, X1 - (GAS + DROP) / 2, 1.9, r"his ``gas'', $m + d$")
    c.segment((X1, 0.4), (X1, 4.0), color=GREY, width=0.7, dash="dashed")
    c.segment((X0, 0.4), (X0, 3.0), color=GREY, width=0.7, dash="dashed")
    say(c, (X0 + X1) / 2, 0.2, "the lengths are not to scale", color=GREY)
