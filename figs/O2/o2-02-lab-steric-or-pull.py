"""O2, Chapter 2, fig:add-lab-bars. Both rows of the lab as heights of the hydrate over the C=O form."""

from _o2_02 import CENTRE, FULL, GREY, K, figure, height, mol, number, page, say, tint

H = 3.4
WARM = "#B45309"
ONE = (("ethanal", ("ethanal",)), ("propanal", ("propanal",)), ("2-methylpropanal", ("2-methyl-", "propanal")), ("2,2-dimethylpropanal", ("2,2-di-", "methyl-", "propanal")))
TWO = (("acetone", ("acetone",)), ("butane-2,3-dione", ("butane-", "2,3-dione")), ("pyruvic acid", ("pyruvic", "acid")), ("pyruvate ion", ("the pyru-", "vate ion")))
SIDE = {"ethanal": r"$\mathrm{H}$", "propanal": r"$\mathrm{CH_3}$", "2-methylpropanal": r"$\mathrm{(CH_3)_2}$", "2,2-dimethylpropanal": r"$\mathrm{(CH_3)_3}$"}


@figure("o2-02-lab-steric-or-pull", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two groups of four bars. Left, with groups that get larger: ethanal -0.5, propanal +0.4, 2-methylpropanal +1.7, 2,2-dimethylpropanal +3.6 kJ/mol. Right, with groups that pull: "
            "acetone +15.4, butane-2,3-dione -1.7, pyruvic acid -0.8, the pyruvate ion +7.0 kJ/mol.")
def bars(c):
    page(c, FULL, H)
    zero, unit = 2.35, 0.33
    y = lambda g: zero + unit * g
    for g in (0, 5, 10, 15):
        c.segment((1.15, y(g)), (13.35, y(g)), color="light" if g else "ink", width=0.7)
        c.text((1.05, y(g)), f"${g:+d}$" if g else "$0$", pos="left", gap=0, size="footnotesize")
    c.text((0.2, y(7.5)), r"\rotatebox{90}{$\Delta G^\circ$ at 25 °C, kJ/mol}")
    for x0, rows, ink, head in ((1.3, ONE, WARM, "Row 1: a larger crowd"), (7.55, TWO, CENTRE, "Row 2: groups that pull")):
        say(c, x0 + 2.9, 8.25, head, colour=ink)
        for i, (n, words) in enumerate(rows):
            x, g = x0 + 0.65 + 1.52 * i, height(K[n])
            grey = n == "acetone" or n == "ethanal"
            c.polygon([(x - 0.38, zero), (x + 0.38, zero), (x + 0.38, y(g)), (x - 0.38, y(g))], fill=tint(GREY if grey else ink, 0.45), color=GREY if grey else ink)
            c.text((x, y(g) + 0.28 if g > 0 else zero + 0.28), number(g, 1), size="footnotesize")
            say(c, x, 1.4, *words, size="footnotesize", lead=0.38)
    c.segment((7.32, 0.5), (7.32, 7.9), color="muted", width=0.6, dash="dashed")
