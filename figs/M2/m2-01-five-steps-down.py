"""M2, Chapter 1, fig:cub-five-steps. From the shaker to the cell, each picture a small part of the one before it."""

from _m2_01 import A, FULL, GREY, W, Scene, ball, body, lift, page, panel, salt_grain, salt_heap, salt_sites, tint, words
from chb.figlib import figure

GRAIN = 0.30e9                                                # pm
assert round(GRAIN / A, -4) == 530000


@figure("m2-01-five-steps-down", size=(FULL, 1.95), kind="drawing",
        alt="Five pictures from left to right: a salt shaker, one grain, a face with steps, a layer of ions, one cell. Below stand the lengths 5 centimetres, 0.3 millimetres, 10 nanometres, 2 nanometres and 564 picometres.")
def f(c):
    page(c, FULL, 1.95)
    w = (W - 0.1) / 5
    x = [0.05 + w * (k + 0.5) for k in range(5)]
    for k, (name, size) in enumerate((("shaker", "5 cm"), ("grain", "0.3 mm"), ("steps on a face", "10 nm"), ("one layer", "2 nm"), ("cell", "564 pm"))):
        panel(c, x[k] - w / 2 + 0.07, 1.15, x[k] + w / 2 - 0.07, 4.2)
        words(c, x[k], 4.5, r"\textbf{" + name + "}")
        words(c, x[k], 0.35, size, GREY)
        c.arrow((x[k] - 1.0, 0.78), (x[k] + 1.0, 0.78), both=True, color="muted", width=0.8)
    # the shaker
    a, b = x[0], 1.4
    c.polygon([(a - 0.55, b), (a + 0.55, b), (a + 0.42, b + 1.75), (a - 0.42, b + 1.75)], fill=tint("#0EA5E9", 0.88), color="#0369A1", width=1.0)
    c.polygon([(a - 0.52, b + 0.05), (a + 0.52, b + 0.05), (a + 0.46, b + 1.0), (a - 0.46, b + 1.0)], fill="white", color="muted", width=0.5)
    c.path([(a - 0.46, b + 1.75), (a - 0.36, b + 2.2), (a + 0.36, b + 2.2), (a + 0.46, b + 1.75)], closed=True, fill="#9CA3AF", color="ink", width=0.8)
    for d in (-0.18, 0, 0.18):
        c.circle((a + d, b + 2.06), 0.04, fill="ink", color="ink", width=0.3)
    for k, (planes, spin) in enumerate(salt_heap(3, 9)):
        body(c, (a - 0.32 + 0.16 * (k % 5), b + 0.18 + 0.2 * (k // 5)), planes, 0.12, spin, colour="#F1F5F9", width=0.4)
    body(c, (x[1], 2.55), salt_grain(1, 1, 1, 0.05), 1.3, 28, 32, colour="#EEF2F7")
    # steps of whole layers: three terraces
    for k in range(4):
        u = 1.15 * lift((0.19 * k, 0, 0.2 * k), 24, 35)
        body(c, (x[2] + u[0], 2.3 + u[1]), salt_grain(1.6 - 0.38 * k, 1.1, 0.2, 0.0), 1.15, 24, 35, colour="#EEF2F7")
    d = 0.33
    for i in range(7):
        for j in range(8):
            na = (i + j) % 2
            ball(c, (x[3] - 3 * d + i * d, 2.67 - 3.5 * d + j * d), "Na" if na else "Cl", 0.11 if na else 0.185, show="none")
    s = Scene(c, (x[4], 2.67), 1.55, 22, 14)
    s.box()
    for p, e, _ in salt_sites():
        s.ball(p, e, 0.065 if e == "Na" else 0.095, show="none")
    s.paint()
