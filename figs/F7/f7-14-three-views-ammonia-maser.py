"""F7, Chapter 14, fig:flx-three-views. A closed bottle of ammonia, the molecule with its umbrella, and its twelve moves."""

from _f7_14 import MIRROR, NH, TURN, ammonia, model, page, square, tint

from chb.figlib import FULL, figure

ROWS2 = (("E", "(123)", "(132)"), ("(12)", "(13)", "(23)"))


@figure("f7-14-three-views-ammonia-maser", size=(FULL, 2.75), kind="three-views",
        alt="Three views of ammonia. What you see: a closed bottle with a label and a warning sign in a laboratory. What the particles do: the pyramid of ammonia with the nitrogen atom above the three hydrogen atoms, a double arrow, and the pyramid with the nitrogen atom below. What the symbols say: the six exchanges of three atoms, and the same six with a star.")
def views(c):
    page(c, FULL, 2.75)
    for x, words in ((2.2, "what you see"), (6.75, "what the particles do"), (11.2, "what the symbols say")):
        c.text((x, 6.55), words)
    glass = tint("#94A3B8", 0.72)
    c.segment((0.5, 0.75), (3.9, 0.75), color="ink", width=1.6)
    c.path([(1.15, 0.8), (1.15, 3.7), (1.75, 4.45), (1.75, 4.95), (2.65, 4.95), (2.65, 4.45), (3.25, 3.7), (3.25, 0.8)], closed=True, color="ink", fill=glass, width=1.3)
    square(c, (1.62, 4.95), (2.78, 5.6), fill="#1F2937", width=1.0)
    square(c, (1.3, 1.3), (3.1, 3.45), color="muted", fill="white", width=0.8)
    c.text((2.2, 3.1), "ammonia", size="small")
    c.path([(2.2, 2.75), (2.8, 2.15), (2.2, 1.55), (1.6, 2.15)], closed=True, color="#BE123C", fill="white", width=1.8)
    c.segment((2.2, 2.45), (2.2, 2.05), width=2.2)
    c.circle((2.2, 1.85), 0.045, fill="ink", color="ink")
    for h, y in ((0.381, 4.35), (-0.381, 1.75)):
        model(c, (26, 14, 1.15, (6.75, y)), ammonia(h), NH, ("N", "H", "H", "H"), ("", "#FFFFFF", "#FFFFFF", "#FFFFFF"), 0.28, "N")
    c.path([(6.75, 3.6), (6.75, 2.75)], arrow="<->", width=1.6, color=TURN)
    for k, star in enumerate(("", "*")):
        y0 = 3.75 - 2.45 * k
        square(c, (9.35, y0 - 0.35), (13.1, y0 + 1.75), color="light", fill=tint(MIRROR if k else TURN, 0.9))
        for j, line in enumerate(ROWS2):
            for i, word in enumerate(line):
                c.text((10.0 + 1.22 * i, y0 + 1.15 - 0.9 * j), ("star" if word == "E" else word + star) if k else word, size="small")
