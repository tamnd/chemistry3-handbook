"""F6, Chapter 7, fig:krl-three-views. Hydrogen, chlorine and hydrogen chloride as volumes, as molecules and as numbers."""

from _f6_07 import FULL, GREY, INKS, SLIP, box, ch, figure, molecule, page, say, tint


COLS = (("hydrogen", "H2", ("H", "H"), 1, "1 volume", "2 of H"), ("chlorine", "Cl2", ("Cl", "Cl"), 1, "1 volume", "71 of Cl"),
        ("hydrogen chloride", "HCl", ("H", "Cl"), 2, "2 volumes", "1 of H and 35.5 of Cl"))


@figure("f6-07-three-views-hcl", size=(FULL, 3.0), aspect="auto", kind="three-views",
        alt="Three rows. (a) What you measure: one volume of hydrogen, one volume of chlorine, two volumes of hydrogen chloride. (b) "
            "What the molecules are: three H H, three Cl Cl, six H Cl. (c) What the numbers say, for one molecule: 2 of H; 71 of "
            "Cl; 1 of H and 35.5 of Cl. The 2 and the 1 have an orange ring.")
def three_views_hcl(c):
    page(c, FULL, 3.0)
    for y, words in ((6.0, ["(a) What you", "measure"]), (3.7, ["(b) What the", "molecules are"]), (1.1, ["(c) What the", "numbers say"])):
        say(c, 0.05, y, words, pos="right", color=GREY)
    for y in (4.75, 2.05):
        c.segment((0.05, y), (13.4, y), color=GREY, width=0.6, dash="dashed")
    x = 2.9
    for k, (name, formula, atoms, n, volumes, numbers) in enumerate(COLS):
        wide = 1.75 * n
        ink = "#D9E2EC" if k == 0 else tint(INKS["Cl"], 0.72) if k == 1 else "#EEF3F0"
        for q in range(n):
            box(c, x + 1.9 * q, 5.15, x + 1.9 * q + 1.75, 6.55, ink, GREY, 1.2)
            for r in range(3):
                molecule(c, x + 1.9 * q + 0.87, 4.25 - 0.78 * r, atoms, 0.26, words=True, size="footnotesize")
        m = x + (wide + 0.15 * (n - 1)) / 2
        say(c, m, 7.25, [name], color=INKS["H"] if k == 0 else INKS["Cl"])
        say(c, m, 6.85, volumes, color=GREY)
        say(c, m, 1.45, ch(formula), size="normalsize")
        if k == 1:
            say(c, m, 0.75, numbers)
        else:
            a = m - (0.45 if k == 0 else 1.55)
            say(c, a, 0.75, numbers[0], color=SLIP)
            c.circle((a, 0.75), 0.23, n=30, color=SLIP, width=1.6)
            say(c, a + 0.35, 0.75, numbers[2:], pos="right")
        if k < 2:
            say(c, x + wide + (0.55 if k == 0 else 0.6), 5.85, "+" if k == 0 else "=", size="Large")
        x += wide + (1.1 if k == 0 else 1.2)
    assert 3 * 2 == 6 * 1
