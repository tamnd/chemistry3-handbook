"""E3, Chapter 11, fig:hur-lab-squares. The field of 200 squares after three rounds with the digits of the page."""

from _e3_11 import FULL, HEAT, INK, LIVE, figure, page, tint, words

DIGITS = """18261 96146 49956 34045 78065 50850 98530 57434 87709 43943 33202 04102 08934 86762 78618 31149 67024 35020 83951 81881
76332 83563 93361 16801 86198 00652 03076 29888 66343 23984 29929 29816 84578 76823 01738 75393 08343 50009 96268 95206
38339 69600 60767 52270 94443 80551 57148 61172 67101 69740 59109 42693 36435 32382 02154 06284 97377 62990 85365 08985
52777 67612 60167 46400 31203 96567 51857 06351 71437 76781 81551 71378 04062 72909 00448 26844 07865 20362 38546 00006
83888 51921 77266 15940 56946 73227 00635 16512 81144 74563 24100 93147 46750 35841 66077 81822 95557 44757 05017 29896"""


def play(rounds):
    """The round in which each of the 200 squares was crossed (0 if it is still there), and the counts."""
    digits, k = [int(d) for d in "".join(DIGITS.split())], 0
    state, counts = [0] * 200, [200]
    for n in range(1, rounds + 1):
        for i in range(200):
            if state[i] == 0:
                if digits[k % len(digits)] < 5:
                    state[i] = n
                k += 1
        counts.append(state.count(0))
    return state, counts


assert play(9)[1] == [200, 100, 51, 29, 12, 6, 2, 1, 1, 0]


@figure("e3-11-lab-crossed-squares", size=(FULL, 3.05), aspect="auto", kind="drawing",
        alt="A field of 10 rows with 20 squares. After three rounds 171 squares are crossed out and pale, and 29 are green. Under the field "
            "stand the counts 200, 100, 51 and 29, with arrows between them.")
def squares(c):
    page(c, FULL, 3.05)
    state, counts = play(3)
    s, x0, y0 = 0.58, 0.93, 7.45
    for i, n in enumerate(state):
        a, b = x0 + s * (i % 20), y0 - s * (i // 20)
        c.polygon([(a, b), (a + 0.92 * s, b), (a + 0.92 * s, b - 0.92 * s), (a, b - 0.92 * s)], fill=tint(LIVE, 0.45) if n == 0 else "white", color=LIVE if n == 0 else "muted", width=1.0 if n == 0 else 0.5)
        if n:
            c.segment((a + 0.1, b - 0.1), (a + 0.92 * s - 0.1, b - 0.92 * s + 0.1), color="muted", width=0.8)
            c.segment((a + 0.1, b - 0.92 * s + 0.1), (a + 0.92 * s - 0.1, b - 0.1), color="muted", width=0.8)
    for k, n in enumerate(counts):
        x = 2.2 + 3.0 * k
        words(c, x, 1.0, str(n), color=LIVE if k == 3 else INK)
        if k:
            c.arrow((x - 2.5, 1.0), (x - 0.5, 1.0), color=HEAT, width=1.4)
            words(c, x - 1.5, 0.55, f"round {k}", color=HEAT)
