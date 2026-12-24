"""O2, Chapter 2, fig:add-check-glass. Three glasses with twenty molecules each, and three molecules in another order."""

from _o2_02 import CENTRE, FULL, K, ce, figure, glass, mixed, page, say, share, sk, tag

H = 2.9
GLASSES = (("A", "2,2-dimethylpropanal"), ("B", "methanal"), ("C", "butane-2,3-dione"))


@figure("o2-02-check-which-glass", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three glasses with twenty dots each. Glass A has 4 full dots, glass B has 20 and glass C has 13. Below, in another order, are the molecules "
            "butane-2,3-dione, 2,2-dimethylpropanal and methanal. A full dot is a hydrate and a ring is a molecule with C=O.")
def which_glass(c):
    page(c, FULL, H)
    for k, (letter, name) in enumerate(GLASSES):
        x = 1.0 + 4.3 * k
        glass(c, x, 3.55, 2.85, 3.3)
        n = 20 if name == "methanal" else {"A": 4, "C": 13}[letter]
        assert abs(n / 20 - share(K[name])) < 0.03, (n, share(K[name]))
        for i, on in enumerate(mixed(20, n)):
            c.circle((x + 0.42 + 0.5 * (i % 5), 3.95 + 0.62 * (i // 5)), 0.155, color=CENTRE if on else "ink", width=0.9, fill=CENTRE if on else "white")
        tag(c, x - 0.45, 6.5, letter)
    c.segment((0.1, 3.1), (13.35, 3.1), color="light", width=0.8)
    for x, name, say_it in ((2.4, "butane-2-3-dione", "butane-2,3-dione"), (6.7, "2-2-dimethylpropanal", "2,2-dimethylpropanal"), (11.0, "", "methanal")):
        if name:
            sk(c, name, x, 1.85, bond=0.6)
        else:
            c.text((x, 1.85), ce("H2C=O"), size="normalsize")
        say(c, x, 0.4, say_it)
