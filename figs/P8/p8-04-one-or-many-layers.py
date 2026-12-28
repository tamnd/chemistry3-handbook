from _p8_04 import EDGE, FULL, GREY, HEAD, MARK, TAIL, chain, figure, page, polar, pool, words

COLOURS = "real"
S = 1.0                                                      # cm for each nanometre


def fat(c, p, angle, spread=0.13, length=1.0, up=(1, 0, -1)):
    """Three short tails with one head."""
    for k in up:
        q = polar(p, angle + 90, spread * k)
        c.path(chain(q, angle - 5 * k, length, 9, 0.035), color=TAIL, width=1.1)
    c.circle(p, 0.17, fill=HEAD, color="white", width=0.5, layer=MARK)


@figure("p8-04-one-or-many-layers", size=(FULL, 2.3), kind="particles",
        alt="Three films on water. Left, molecules that lie flat, with their three tails along the water: 0.5 nanometres. Middle, one row "
            "with heads in the water and three short tails up: 1.3 nanometres, as measured. Right, three rows on top of each other: 4 "
            "nanometres.")
def layers(c):
    page(c, FULL, 2.3)
    y = 1.25
    for x, top, what, size in ((2.0, 0.5, "lying", "0.5 nm"), (6.7, 1.3, "one row", "1.3 nm, as measured"), (11.3, 3.9, "three rows", "4 nm")):
        pool(c, x - 1.7, 0.75, x + 1.7, y)
        words(c, x, 0.3, f"{what}: {size}")
        c.segment((x + 1.72, y + top), (x + 1.95, y + top), color=GREY, width=0.8)
        c.arrow((x + 1.83, y), (x + 1.83, y + top), color=GREY, width=0.9, both=top > 1)
    for k in range(3):
        p = (0.55 + 1.12 * k, y + 0.12)
        for h in (0.0, 0.17, 0.33):
            c.path(chain((p[0], p[1] + h * 0.9), 0, 0.93, 9, 0.03), color=TAIL, width=1.1)
        c.circle((p[0] - 0.05, p[1]), 0.17, fill=HEAD, color="white", width=0.5, layer=MARK)
    for x, rows in ((6.7, 1), (11.3, 3)):
        for j in range(rows):
            for k in range(6):
                fat(c, (x - 1.4 + 0.56 * k, y + 0.12 + 1.3 * j), 90)
    words(c, 0.5, 0.98, "water", pos="right", colour=EDGE)
