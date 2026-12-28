"""M3, Chapter 5, fig:idx-free-size. A rod that is pulled, a pole and a plate that are bent: twice the mass gives 2, 4 and 8 times the stiffness."""

from _propmap import FULL, LOAD, METAL, RIGHT, arrow, card, figure, page, say, tint


@figure("m3-05-free-size-decides", size=(FULL, 3.2), kind="drawing",
        alt="Three cards. A rod that is pulled has a free section, and with twice the mass it is twice as stiff. A pole that is bent has a free radius, and with twice the mass it is four times as stiff. "
            "A plate that is bent has a fixed width and a free thickness, and with twice the mass it is eight times as stiff.")
def parts(c):
    page(c, FULL, 3.2)
    names = ("a rod, pulled", "a pole, bent", "a plate, bent")
    sizes = ("section free", "radius free", "thickness free")
    for k in range(3):
        x = 0.15 + 4.45 * k
        card(c, x, 0.25, x + 4.25, 7.9, r=0.15)
        say(c, x + 2.12, 7.5, rf"\textbf{{{names[k]}}}")
        say(c, x + 2.12, 3.95, sizes[k], color=RIGHT)
        say(c, x + 1.05, 2.0, "mass 1")
        say(c, x + 3.1, 2.0, "mass 2")
        say(c, x + 1.05, 1.45, "stiffness 1")
        say(c, x + 3.1, 1.45, f"stiffness {2 ** (k + 1)}", color=LOAD)
        say(c, x + 2.12, 0.75, ("the same share", "twice the share", "three times in a row")[k] if k < 0 else ("$S \\propto m$", "$S \\propto m^2$", "$S \\propto m^3$")[k])
        arrow(c, (x + 1.8, 2.95), (x + 2.35, 2.95))
    x = 0.15 + 2.12
    c.rounded_rect(x - 1.1, 5.55, x + 1.1, 5.85, 0.05, color=METAL, width=0.9, fill=tint(METAL, 0.55))
    arrow(c, (x + 1.15, 5.7), (x + 1.95, 5.7), LOAD, 2.0)
    arrow(c, (x - 1.15, 5.7), (x - 1.95, 5.7), LOAD, 2.0)
    for k in (1, 2):
        x = 0.15 + 4.45 * k + 2.12
        h = 0.3 if k == 1 else 0.16
        if k == 1:
            c.rounded_rect(x - 1.7, 5.4, x + 1.7, 5.4 + h, 0.05, color=METAL, width=0.9, fill=tint(METAL, 0.55))
        else:
            c.polygon([(x - 1.85, 5.35), (x + 1.35, 5.35), (x + 1.85, 5.95), (x - 1.35, 5.95)], color=METAL, width=0.9, fill=tint(METAL, 0.7))
            c.polygon([(x - 1.85, 5.35), (x + 1.35, 5.35), (x + 1.35, 5.35 - h), (x - 1.85, 5.35 - h)], color=METAL, width=0.9, fill=tint(METAL, 0.45))
        base = 5.4 if k == 1 else 5.19
        for s in (-1.4, 1.2 if k == 2 else 1.4):
            c.polygon([(x + s, base), (x + s - 0.2, base - 0.38), (x + s + 0.2, base - 0.38)], color="ink", width=0.8, fill="white")
        arrow(c, (x, 6.95), (x, 5.72), LOAD, 2.0)
    for k, r in ((0, 0.3), (1, 0.3)):
        x = 0.15 + 4.45 * k
        for u, q in ((1.05, r), (3.1, r * 2**0.5)):
            c.circle((x + u, 2.95), q, color=METAL, width=1.0, fill=tint(METAL, 0.55))
    x = 0.15 + 4.45 * 2
    for u, q in ((1.0, 0.11), (3.2, 0.22)):
        c.polygon([(x + u - 0.75, 2.95 - q), (x + u + 0.75, 2.95 - q), (x + u + 0.75, 2.95 + q), (x + u - 0.75, 2.95 + q)], color=METAL, width=1.0, fill=tint(METAL, 0.55))
