"""A2, Chapter 9, fig:exh-door. A turning door from above, with a short and with a long exposure."""

from _a2_09 import FULL, GREY, STRUT, figure, math, page

R = 1.75


@figure("a2-09-turning-door", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two circles, each a turning door seen from above with a curved arrow. Left, with a short exposure, one white wing and one black wing are sharp. "
            "Right, with a long exposure, the whole disc is an even grey.")
def door(c):
    page(c, FULL, 2.2)
    for x, head, words in ((3.4, "short exposure", "a wing, white or black"), (10.0, "long exposure", "the mean of both: grey")):
        y = 2.75
        c.circle((x, y), R, color="ink", width=0.8, fill="white" if x < 5 else "#9CA3AF")
        if x < 5:
            a = math.radians(28)
            u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
            for side, fill in ((1, "white"), (-1, "#111827")):
                pts = [(x + side * p * R * u[0] + q * v[0], y + side * p * R * u[1] + q * v[1]) for p, q in ((0, -0.11), (0.97, -0.11), (0.97, 0.11), (0, 0.11))]
                c.polygon(pts, color="ink", fill=fill, width=1.0)
        c.circle((x, y), 0.12, color="ink", fill="ink")
        for a0 in (60, 240):
            c.arc((x, y), R + 0.25, a0, a0 + 55, color=GREY, width=1.2, arrow="->")
        c.text((x, 5.2), STRUT + head)
        c.text((x, 0.35), STRUT + words, color="mutedtext")
