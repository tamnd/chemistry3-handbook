"""P2, Chapter 2, fig:sol-ans-lamp. The answer to a problem: the particles at the three points of the graph."""

from _p2_02_prob import box, charge, disc, spread

from chb.figlib import FULL, figure

# one disc for 0.25 mmol; the start has 4 Ba and 8 OH, and each 5 mL bring one Mg and one SO4
START = {"Ba^2+": 4, "OH-": 8}


def after(n):
    """The free ions and the units of each solid after n units of magnesium sulfate."""
    solid = min(n, 4)
    free = {"Ba^2+": 4 - solid, "OH-": 8 - 2 * solid, "Mg^2+": n - solid, "SO4^2-": n - solid}
    return {k: v for k, v in free.items() if v}, solid


assert charge(START) == 0 and all(charge(after(n)[0]) == 0 for n in range(8))
assert after(2) == ({"Ba^2+": 2, "OH-": 4}, 2) and after(4) == ({}, 4) and after(6)[0] == {"Mg^2+": 2, "SO4^2-": 2}
WORDS = (("Ba^2+", "barium"), ("SO4^2-", "sulfate"), ("Mg^2+", "magnesium"), ("OH-", "hydroxide"))


@figure("p2-02-answer-lamp", size=(FULL, 2.75), kind="particles",
        alt="Three boxes. P: two barium and four hydroxide ions are free, and two units of each solid lie on the floor. Q: "
            "no ion is free, and four units of each solid lie on the floor. R: the same solids, and two magnesium and two "
            "sulfate ions are free.")
def lamp_answer(c):
    w, h = 8.5, 8.4
    for k, (tag, n) in enumerate((("P, 10 mL", 2), ("Q, 20 mL", 4), ("R, 30 mL", 6))):
        x = k * (w + 0.7)
        free, solid = after(n)
        box(c, x, 0, x + w, h)
        if free:
            spread(c, free, x + 0.1, 3.4, x + w - 0.1, h - 0.1, 3 + k, gap=0.3)
        for i in range(solid):                                      # a pile of BaSO4, two rows
            for j, name in enumerate(("Ba^2+", "SO4^2-") if i % 2 else ("SO4^2-", "Ba^2+")):
                disc(c, (x + 0.66 + 1.13 * i, 0.68 + 1.14 * j), name)
        for i in range(solid):                                      # a pile of Mg(OH)2: one Mg between two OH
            for j, name in enumerate(("OH-", "Mg^2+", "OH-")):
                disc(c, (x + 5.4 + 0.85 * i, 0.5 + 0.84 * j), name)
        c.text((x + w / 2, h + 0.55), tag)
    for x, (n, words) in zip((1.0, 7.4, 13.6, 20.6), WORDS, strict=True):
        disc(c, (x, -1.05), n)
        c.text((x + 0.8, -1.05), words, pos="right", gap=0)
