"""T4, Chapter 4, Section 4. A search in numbers: each dot stands for a hundred runs. Then the three things that stayed."""

from _t4_04 import FULL, GREY, IRON, KALI, STONE, figure, page, says, tint, words

H = 2.5


@figure("t4-04-ten-thousand-trials", size=(FULL, H), kind="drawing",
        alt="Left, sixty-five grey dots in five rows: each stands for a hundred runs, 6500 runs with more than 2500 mixtures until 1910. An arrow leads to three circles of different size on the right: iron, a little alumina, a trace of potassium.")
def way(c):
    page(c, FULL, H)
    for k in range(65):
        c.circle((0.6 + 0.52 * (k % 13), 4.6 - 0.62 * (k // 13)), 0.17, color=GREY, width=0.8, fill=tint(GREY, 0.6))
    words(c, 0.4, 5.6, "one dot: a hundred runs", pos="right", colour="mutedtext")
    words(c, 3.7, 1.0, ["6500 runs, more than", "2500 mixtures, until 1910"])
    c.arrow((7.35, 3.4), (8.3, 3.4), width=1.6)
    c.circle((9.6, 3.6), 1.0, color=IRON, width=1.4, fill=tint(IRON, 0.5))
    words(c, 9.6, 3.6, "iron")
    c.circle((11.5, 4.6), 0.35, color=STONE, width=1.4, fill=tint(STONE, 0.5))
    words(c, 12.0, 4.6, "alumina", pos="right")
    c.circle((11.5, 2.9), 0.18, color=KALI, width=1.4, fill=tint(KALI, 0.5))
    words(c, 11.85, 2.9, "potassium", pos="right")
    words(c, 10.7, 1.6, "what stayed")
    says(c, 13.3, 0.35, "drawn: no amounts")
