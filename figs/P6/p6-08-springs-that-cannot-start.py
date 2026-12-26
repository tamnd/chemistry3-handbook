"""P6, Chapter 8, fig:qui-cannot-start. The ladders of a spring in lead and in diamond, with the springs on each level."""

from _p6_08 import BACK, FACTOR, FULL, GREY, MANY, ROOM, SMALL, exp, hatch, page, part, rect, words

from chb.figlib import figure

LEAD, STONE = 50, 1300


@figure("p6-08-springs-that-cannot-start", size=(FULL, 3.5), kind="energy-profile",
        alt="Energies from 0 to 1400 kelvin. The ladder of lead has 28 narrow steps of 50. Its lowest eight levels hold 154, 131, 110, 93, "
        "79, 67, 56 and 48 of a thousand springs. The ladder of diamond has two levels, at 0 with 987 and at 1300 with 13. The field of "
        "kT ends at 298.")
def f(c):
    page(c, FULL, 3.5)

    def at(e):
        return 1.15 + 7.0 * e / 1400

    def share(step, n):
        return 1000 * exp(-n * step / ROOM) * (1 - exp(-step / ROOM))

    assert [round(share(LEAD, n)) for n in range(8)] == [154, 131, 110, 93, 79, 67, 56, 48] and [round(share(STONE, n)) for n in range(3)] == [
        987,
        13,
        0,
    ]
    hatch(c, 1.4, at(0), 13.0, at(ROOM), color=GREY, step=0.32, width=0.4)
    c.segment((1.4, at(ROOM)), (13.0, at(ROOM)), color=GREY, width=0.8, dash="dashed", layer=BACK)
    words(c, 13.0, at(ROOM) + 0.3, "$kT$ at 25 °C", pos="left", color=GREY)
    c.segment((1.4, at(0) - 0.1), (1.4, at(1400) + 0.15), width=0.9, arrow="->")
    for e in range(0, 1401, 200):
        c.segment((1.3, at(e)), (1.4, at(e)), width=0.9)
        words(c, 1.2, at(e), str(e), pos="left", size=SMALL)
    words(c, 1.0, at(1400) + 0.5, "energy, as $\\varepsilon/k$ in K", pos="right", size=SMALL)
    for n in range(28):
        c.segment((3.4, at(LEAD * n)), (5.9, at(LEAD * n)), color=MANY, width=1.2)
        w = 2.5 * share(LEAD, n) / 1000
        if w > 0.02:
            rect(c, 3.4, at(LEAD * n), 3.4 + w, at(LEAD * n) + 0.17, color=MANY, fill=MANY, k=0.3, width=0.4)
        if n < 8:
            x, pos = ((3.3, "left"), (6.0, "right"))[n % 2]
            rect(
                c,
                *((2.62, at(LEAD * n) - 0.15, 3.3, at(LEAD * n) + 0.15) if pos == "left" else (6.0, at(LEAD * n) - 0.15, 6.65, at(LEAD * n) + 0.15)),
                color="white",
                fill="white",
                k=0,
                width=0.1,
            )
            words(c, x, at(LEAD * n), str(round(share(LEAD, n))), pos=pos, size=SMALL, color=MANY)
    for n in (0, 1):
        c.segment((8.4, at(STONE * n)), (10.9, at(STONE * n)), color=FACTOR, width=1.8)
        rect(c, 8.4, at(STONE * n), 8.4 + 2.5 * share(STONE, n) / 1000, at(STONE * n) + 0.17, color=FACTOR, fill=FACTOR, k=0.3, width=0.4)
        rect(c, 11.0, at(STONE * n) - 0.02, 11.75, at(STONE * n) + 0.36, color="white", fill="white", k=0, width=0.1)
        words(c, 11.05, at(STONE * n) + 0.17, str(round(share(STONE, n))), pos="right", color=FACTOR)
    words(c, 4.65, 0.55, "lead, steps of 50 K", color=MANY)
    words(c, 9.65, 0.55, "diamond, steps of 1300 K", color=FACTOR)


assert part
