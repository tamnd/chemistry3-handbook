"""O3, Chapter 6: volume has two parts."""

from _o3_06 import GREY, IN, OUT, ball, dots, frame, math, page, water, words

from chb.figlib import FULL, figure


@figure("o3-06-volume-has-two-parts", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Four frames. Above, the partners: when a bond forms two balls come together and the volume gets smaller; when a bond breaks they part and it gets larger. Below, the solvent: when charges grow the water molecules crowd in "
            "and the volume gets smaller; when charges vanish they go apart and it gets larger.")
def volume_has_two_parts(c):
    page(c, FULL, 3.0)
    for j, y in ((0, 3.95), (1, 0.45)):
        c.text((0.4, y + 1.55), r"\rotatebox{90}{" + ("the partners", "the solvent")[j] + "}", gap=0)
        for i, x in ((0, 0.85), (1, 7.3)):
            frame(c, x, y, x + 6.15, y + 3.1, IN if i == 0 else OUT, 0.96)
            words(c, x + 3.07, y + 2.75, (("a bond forms", "a bond breaks"), ("charges grow", "charges vanish"))[j][i])
            words(c, x + 3.07, y + 0.32, ("smaller: $\\Delta V^\\ddagger$ negative", "larger: $\\Delta V^\\ddagger$ positive")[i], IN if i == 0 else OUT)
            c.arrow((x + 2.75, y + 1.55), (x + 3.4, y + 1.55), color="ink", width=1.1)
            for k, m in ((i, x + 1.4), (1 - i, x + 4.75)):              # k = 0: apart or without charge, k = 1: together or with charge
                if j == 0:
                    d = 0.62 if k == 0 else 0.4
                    ball(c, m - d, y + 1.55, IN, "", 0.3, 0.4)
                    ball(c, m + d, y + 1.55, OUT, "", 0.3, 0.4)
                    if k:
                        dots(c, (m - 0.17, y + 1.55), (m + 0.17, y + 1.55), "ink", 3, 0.03)
                else:
                    ball(c, m, y + 1.55, IN if k else GREY, "$+$" if k else "", 0.3, 0.7)
                    for q in range(5):
                        a = math.radians(90 + 72 * q)
                        r = 0.62 if k else 0.85
                        water(c, m + 1.18 * r * math.cos(a), y + 1.55 + r * math.sin(a), 90 + 72 * q if k else 40 + 137 * q, 0.13)
