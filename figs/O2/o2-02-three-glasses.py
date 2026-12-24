"""O2, Chapter 2, fig:add-three-glasses. A hundred molecules each of methanal, ethanal and acetone in water at 25 °C."""

from _o2_02 import CENTRE, FULL, K, ce, dots, figure, glass, mixed, page, say, share, sk

H = 3.25
STEP, R = 0.315, 0.105


@figure("o2-02-three-glasses", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three glasses with a hundred dots each. Methanal: a hundred full dots, and the words 1 in 2,000 has C=O. Ethanal: 55 full dots and 45 open "
            "rings, spread evenly. Acetone: a hundred open rings, and the words 1 in 500 is a hydrate. A key says that a full dot is a hydrate and a "
            "ring is a molecule with C=O.")
def three_glasses(c):
    page(c, FULL, H)
    for k, (name, under) in enumerate((("methanal", "1 in 2,000 has C=O"), ("ethanal", "55 of 100 are hydrates"), ("acetone", "1 in 500 is a hydrate"))):
        x = 0.45 + 4.45 * k
        glass(c, x, 2.3, 3.45, 4.3, level=0.87)
        n = round(100 * share(K[name]))
        order = mixed(100, n)
        for i, on in enumerate(order):
            p = (x + 0.3 + STEP * (i % 10), 2.62 + STEP * (i // 10))
            c.circle(p, R, color=CENTRE if on else "ink", width=0.8, fill=CENTRE if on else "white")
        c.text((x + 1.72, 7.05), r"\strut " + name)
        say(c, x + 1.72, 1.85, under)
        if name != "methanal":
            sk(c, name, x + 1.72, 7.75, bond=0.5)
        else:
            c.text((x + 1.72, 7.75), ce("H2C=O"))
    dots(c, 1.6, 0.75, 1, 1, 1, r=0.12)
    say(c, 1.9, 0.75, "the hydrate", pos="right")
    dots(c, 5.4, 0.75, 1, 0, 1, r=0.12)
    say(c, 5.7, 0.75, "the molecule with C=O", pos="right")
    say(c, 13.2, 0.75, "The water is not drawn.", pos="left", colour="mutedtext")
