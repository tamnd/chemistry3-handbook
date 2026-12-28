"""E3, Chapter 9, fig:nos-check-cup. Three closed cups with twelve molecules each, whose places are left out."""

from _e3_09 import (
    FAT,
    FAT_LIGHT,
    FULL,
    GREY,
    SMELL,
    WATER,
    ball,
    figure,
    page,
    tint,
    words,
)


@figure("e3-09-check-which-cup", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three closed cups A, B and C, half full. A has water at 10 degrees, B water at 50 degrees, and C milk at 10 degrees with "
            "small drops of fat. The words how many are in the air of each cup, and twelve open balls stand below it.")
def cups(c):
    page(c, FULL, 2.35)
    for k, (name, what) in enumerate((("A", "water, 10 °C"), ("B", "water, 50 °C"), ("C", "milk, 10 °C"))):
        x = 2.35 + 4.38 * k
        c.polygon([(x - 1.0, 1.75), (x + 1.0, 1.75), (x + 1.0, 3.1), (x - 1.0, 3.1)], fill=tint(WATER, 0.8), color=None)
        c.segment((x - 1.0, 3.1), (x + 1.0, 3.1), color=WATER, width=0.9)
        if name == "C":
            for dx, dy in ((-0.7, 0.3), (-0.3, 0.75), (0.1, 0.35), (0.45, 0.95), (0.7, 0.4), (-0.65, 1.05), (0.05, 1.05)):
                c.circle((x + dx, 1.75 + dy), 0.13, fill=FAT_LIGHT, color=FAT, width=0.9)
        c.path([(x - 1.0, 4.7), (x - 1.0, 1.75), (x + 1.0, 1.75), (x + 1.0, 4.7)], color=GREY, width=1.6)
        c.segment((x - 1.12, 4.7), (x + 1.12, 4.7), color=GREY, width=3.2)
        words(c, x, 3.9, "how many?", color=SMELL)
        words(c, x, 5.35, f"cup {name}")
        for j in range(12):
            ball(c, x - 0.66 + 0.265 * (j % 6), 1.3 - 0.26 * (j // 6), 0.09, full=False)
        words(c, x, 0.4, what)
