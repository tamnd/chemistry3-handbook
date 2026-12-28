"""M3, Chapter 14, fig:las-what-ends-a-phone. Four ends of a phone, drawn, without numbers."""

from _m3_14 import (
    BACK,
    COPPER,
    FULL,
    GREY,
    METAL,
    PULL,
    SCRAP,
    WRONG,
    card,
    cross,
    figure,
    page,
    says,
    tint,
    words,
)


@figure("m3-14-what-ends-a-phone", size=(FULL, 2.6), kind="drawing",
        alt="Four small pictures. The cell gets old: less and less fits in, a chemical change. The screen cracks: a flaw in glass. The plug wears out: metal rubs on metal. The programs move on: no material can help.")
def ends(c):
    page(c, FULL, 2.6)
    top = ("the cell gets old", "the screen cracks", "the plug wears out", "the programs move on")
    low = (["a skin grows", "on the carbon"], ["a flaw in glass", "gets long enough"], ["metal rubs", "on metal"], ["no material", "can help"])
    for k in range(4):
        x = 0.1 + 3.34 * k
        card(c, x, 0.8, x + 3.2, 6.45, color=GREY if k < 3 else WRONG)
        words(c, x + 1.6, 6.05, top[k])
        words(c, x + 1.6, 1.5, low[k], colour="mutedtext", line=0.42)
    for k, level in enumerate((0.95, 0.72, 0.5)):
        x = 0.45 + 0.88 * k
        c.rounded_rect(x, 2.6, x + 0.7, 5.0, 0.1, color=METAL, width=1.1, fill="white")
        c.rounded_rect(x + 0.2, 5.0, x + 0.5, 5.18, 0.04, color=METAL, width=1.0, fill=METAL)
        c.polygon([(x + 0.07, 2.67), (x + 0.63, 2.67), (x + 0.63, 2.67 + 2.26 * level), (x + 0.07, 2.67 + 2.26 * level)], color=None, width=0, fill=tint(SCRAP, 0.4))
    x = 3.44
    c.rounded_rect(x + 0.75, 2.35, x + 2.45, 5.4, 0.2, color=METAL, width=1.3, fill="#DCE9F5", layer=BACK)
    for pts in ([(1.0, 4.9), (1.5, 4.2), (1.55, 3.5), (2.2, 2.8)], [(1.5, 4.2), (2.1, 4.5), (2.44, 4.4)], [(1.5, 4.2), (0.95, 3.7), (0.76, 3.6)], [(1.55, 3.5), (1.15, 2.9), (1.1, 2.36)]):
        c.path([(x + u, v) for u, v in pts], color=WRONG, width=1.3)
    x = 6.78
    c.polygon([(x + 0.2, 4.2), (x + 1.9, 4.2), (x + 1.9, 5.2), (x + 0.2, 5.2)], color=METAL, width=1.1, fill=tint(METAL, 0.8))
    c.polygon([(x + 0.7, 4.45), (x + 1.9, 4.45), (x + 1.9, 4.95), (x + 0.7, 4.95)], color=METAL, width=0.9, fill="white")
    c.polygon([(x + 1.35, 2.85), (x + 2.4, 2.85), (x + 2.4, 3.35), (x + 1.35, 3.35)], color=COPPER, width=1.1, fill=tint(COPPER, 0.5))
    c.polygon([(x + 2.4, 2.65), (x + 3.0, 2.65), (x + 3.0, 3.55), (x + 2.4, 3.55)], color=METAL, width=1.1, fill=tint(METAL, 0.5))
    c.path([(x + 0.5, 3.75), (x + 2.6, 3.75)], arrow="<->", color=PULL, width=1.6)
    x = 10.12
    c.rounded_rect(x + 0.75, 2.35, x + 2.45, 5.4, 0.2, color=METAL, width=1.3, fill="white", layer=BACK)
    for i in range(3):
        for j in range(4):
            c.rounded_rect(x + 0.95 + 0.47 * i, 2.75 + 0.6 * j, x + 1.3 + 0.47 * i, 3.1 + 0.6 * j, 0.06, color=PULL, width=0.8, fill=tint(PULL, 0.75))
    cross(c, x + 1.6, 3.85, r=0.6, width=2.6)
    says(c, 13.3, 0.35, "drawn; how often each one happens is not counted here")
