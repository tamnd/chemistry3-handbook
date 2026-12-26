"""E2, Chapter 7: nine dried drops on a dark plate, three of rain, three of tap water and three of bottled water."""

from _e2_07 import FULL, GREY, INK, STUFF, figure, mix, page, words

H = 2.7


@figure("e2-07-lab-dark-plate", size=(FULL, H), kind="drawing",
        alt="A dark round plate from above. On it stand three columns with three drops each. The labels R, T and B lie at the front edge. The three drops under R have left almost nothing, those under T a thin white ring, those under B a strong white ring. Beside the plate the names: R is rain, T is tap, B is bottle.")
def draw(c):
    page(c, FULL, H)
    c.circle((4.0, 3.45), 3.3, n=90, color=INK, fill="#1F2937", width=1.5)
    c.circle((4.0, 3.45), 2.55, n=90, color="#4B5563", width=1.0)
    for x, name, white, wide in ((2.5, "R", 0.13, 0.7), (4.0, "T", 0.55, 1.5), (5.5, "B", 1.0, 3.0)):
        for y in (4.9, 3.75, 2.6):
            shade = mix("#1F2937", white)
            c.circle((x, y), 0.36, n=40, color=shade, fill=mix("#1F2937", 0.07 + 0.12 * white), width=wide)
        c.polygon([(x - 0.27, 1.35), (x + 0.27, 1.35), (x + 0.27, 1.85), (x - 0.27, 1.85)], fill="white", color=GREY, width=0.7)
        words(c, x, 1.6, name)
    words(c, 8.0, 5.6, "R  rain: 0.06 µg in a drop", pos="right")
    words(c, 8.0, 4.9, "T  tap, from a river: 13 µg", pos="right")
    words(c, 8.0, 4.2, "B  bottle, 1000 mg/L: 50 µg", pos="right")
    words(c, 8.0, 3.2, "All three are computed.", GREY, pos="right")
    words(c, 8.0, 2.75, "Your tap water can be", GREY, pos="right")
    words(c, 8.0, 2.3, "as thin as the rain.", GREY, pos="right")
    words(c, 8.0, 1.3, "LAB, DO NOT DRINK", STUFF, pos="right")
