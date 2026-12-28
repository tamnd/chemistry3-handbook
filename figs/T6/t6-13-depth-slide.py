"""T6, Chapter 13, section 6. The still picture of the moving figure."""

from _t6 import LINE, WRONG, mol, page, rect, says, scatter, words
from _t6_13 import shine, star, through

from chb.figlib import BACK, FULL, figure

H = 2.6


@figure("t6-13-depth-slide", size=(FULL, H), kind="graph",
        alt="A layer of 10 millimetres with a lamp on the left, at 3 millimoles per litre. The liquid is yellow near the lamp and grey behind. Seven of eight green stars, where molecules react, lie in the first 3.3 millimetres. A dashed line there says that nine tenths of the light is gone. Behind it violet molecules wait.")
def draw(c):
    page(c, FULL, H)
    x0, w = 2.6, 9.0
    for i in range(90):
        u = through((i + 0.5) / 9, 3)
        rect(c, x0 + w * i / 90, 1.75, x0 + w * (i + 1) / 90 + 0.005, 5.1, colour=None, width=0, fill=shine(u, (158, 165, 178), (255, 214, 100)), layer=BACK)
    rect(c, x0, 1.75, x0 + w, 5.1, colour=LINE, width=1.4)
    for k in range(5):
        c.arrow((1.35, 2.1 + 0.66 * k), (2.45, 2.1 + 0.66 * k), color="#C98A00", width=1.8)
    c.rounded_rect(0.35, 1.85, 1.15, 5.0, 0.15, color=LINE, width=1.2, fill="#FFE27A")
    spots = sorted(scatter(60, x0 + 0.05, 1.8, x0 + w - 0.05, 5.05, r=0.16, seed=8))
    due = 0.0
    for x, y in spots:
        due += 60 * (through((x - x0) / 0.9 - 0.075, 3) - through((x - x0) / 0.9 + 0.075, 3)) / 6.5
        if due >= 1:
            star(c, x, y, 0.17)
            due -= 1
        else:
            mol(c, x, y, "A", 0.11)
    c.segment((x0 + 3.0, 1.75), (x0 + 3.0, 5.45), color=WRONG, width=1.8, dash="dashed")
    words(c, x0 + 3.0, 5.8, "nine tenths of the light is gone", colour=WRONG)
    for d in (0, 2, 4, 6, 8, 10):
        c.segment((x0 + 0.9 * d, 1.67), (x0 + 0.9 * d, 1.75), width=0.8)
        words(c, x0 + 0.9 * d, 1.4, str(d))
    words(c, x0 + w / 2, 0.95, "depth, mm", colour="mutedtext")
    words(c, 0.75, 1.45, "lamp")
    says(c, 13.35, 0.2, "model, 3 mmol/L")
