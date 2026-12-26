"""O3, Chapter 7, fig:ham-answer-ortho. How far the four ortho esters lie from the line."""

from _o3_07 import ESTERS_ORTHO, FULL, PULL, PUSH, bar, figure, lg, name, page, say

OFF = {g: lg(k / 81.7) - (0.07 + 2.48 * s) for (g, k), s in zip(ESTERS_ORTHO.items(), (-0.17, 0.06, 0.22, 0.77), strict=True)}
WORDS = {"CH3": "2.3 times slower", "F": "3.4 times faster", "Cl": "1.3 times slower", "NO2": "8.6 times slower"}
for guest, words in WORDS.items():
    assert abs(10 ** abs(OFF[guest]) - float(words.split()[0])) < 0.06, (guest, OFF[guest])


@figure("o3-07-answer-ortho-leaves", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Four bars from a middle line. Ortho CH3 to the left, 2.3 times slower than foretold. Ortho F to the right, 3.4 times faster. Ortho "
            "Cl to the left, 1.3 times slower. Ortho NO2 far to the left, 8.6 times slower.")
def answer_ortho(c):
    page(c, FULL, 1.75)
    zero, scale = 7.9, 5.2
    for k, (g, v) in enumerate(OFF.items()):
        y = 3.35 - 0.75 * k
        bar(c, zero, y, scale * v, 0.42, PULL if v > 0 else PUSH)
        say(c, 0.3, y, name("o", g), pos="right")
        say(c, zero + 0.15 if v < 0 else zero + scale * v + 0.15, y, WORDS[g], pos="right")
    c.segment((zero, 0.75), (zero, 3.75), color="ink", width=1.1)
    say(c, zero, 4.05, "the line of the nine others", "accent")
    say(c, zero, 0.35, r"distance in $\lg(k/k_0)$", "mutedtext")
