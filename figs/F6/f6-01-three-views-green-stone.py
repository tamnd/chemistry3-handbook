"""F6, Chapter 1, fig:fcm-three-views. Malachite above and copper below in three views."""

from _f6_01 import COPPER, ch, FULL, GREEN, GREY, figure, lump, page, say, tint

from chb.figlib import particles

TITLES = ("(a) What you see", "(b) What the particles do", "(c) What the symbols say")


@figure("f6-01-three-views-green-stone", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames, each with the stone above and the metal below. A: a green lump, and a red piece with a shine. B: copper ions between carbonate and "
            "hydroxide ions, and below copper atoms in close rows. C: the formula of malachite with two copper atoms, and the symbol Cu.")
def views(c):
    page(c, FULL, 2.75)
    x0 = [0.05 + 4.52 * k for k in range(3)]
    for k, title in enumerate(TITLES):
        say(c, x0[k] + 2.16, 6.62, title)
        c.rounded_rect(x0[k], 0.05, x0[k] + 4.32, 6.3, 0.12, color=GREY, width=0.8)
        c.segment((x0[k] + 0.2, 3.0), (x0[k] + 4.12, 3.0), color="light", width=0.8)
    x = x0[0] + 2.16
    lump(c, x, 4.75, 1.25, GREEN, seed=5, k=0.2, n=11)
    for r, dx in ((0.85, -0.05), (0.55, 0.02), (0.28, 0.06)):
        lump(c, x + dx, 4.75, r, GREEN, seed=8, k=0.2 + 0.35 * (r < 0.7), n=12)
    say(c, x, 3.35, "a green stone", color=GREY)
    c.rounded_rect(x - 1.35, 1.1, x + 1.35, 2.1, 0.28, color=COPPER, width=1.2, fill=tint(COPPER, 0.35))
    c.polygon([(x - 0.95, 1.78), (x + 0.55, 1.78), (x + 0.4, 1.95), (x - 0.85, 1.95)], color=None, fill=tint(COPPER, 0.8))
    say(c, x, 0.45, "a red metal that bends", color=GREY)
    x = x0[1]
    for r, row in enumerate((("Cu", "OH", "CO", "Cu", "OH"), ("OH", "Cu", "OH", "Cu", "CO"), ("CO", "Cu", "OH", "Cu", "OH"))):
        for k, kind in enumerate(row):
            p, turn = (x + 0.58 + 0.79 * k, 5.72 - 0.8 * r), 40 + 65 * k + 50 * r
            if kind == "Cu":
                c.circle(p, 0.28, color="ink", fill=COPPER, width=0.6)
                say(c, p[0], p[1], "2+", color="white", size="footnotesize")
            else:
                particles.molecule(c, p, "OH-" if kind == "OH" else "CO3^2-", 0.18 if kind == "OH" else 0.2, turn=turn)
    say(c, x + 2.16, 3.35, "three kinds of ions", color=GREY)
    for r in range(3):
        for k in range(6):
            particles.molecule(c, (x + 0.66 + 0.56 * k + 0.28 * (r % 2), 1.08 + 0.485 * r), "Cu", 0.28)
    say(c, x + 2.16, 0.45, "only copper atoms", color=GREY)
    x = x0[2] + 2.16
    say(c, x, 5.0, ch("Cu2CO3(OH)2"), size="Large")
    say(c, x, 4.25, "malachite, a compound", color=GREY)
    say(c, x, 1.75, ch("Cu"), size="Large")
    say(c, x, 1.0, "copper, an element", color=GREY)
