"""F4, Chapter 1, fig:nam-problem-jars. Three jars of a museum with old labels, and the ions that a laboratory found."""

from _f4_names import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

JARS = (("sel de Glauber", ("Na", "+"), ("SO_4", "2-")), ("cristaux de lune", ("Cu", "2+"), ("CH_3COO", "-")), ("vitriol blanc", ("Zn", "2+"), ("SO_4", "2-")))


@figure("f4-01-problem-three-jars", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="Three closed jars with old labels, and under each the ions that a laboratory found in it. Sel de Glauber: Na+ and "
            "sulfate. Cristaux de lune: Cu2+ and acetate. Vitriol blanc: Zn2+ and sulfate.")
def problem_three_jars(c):
    page(c, FULL, 2.25)
    for k, (name, plus, minus) in enumerate(JARS):
        x = 2.24 + 4.49 * k
        c.rounded_rect(x - 1.75, 1.75, x + 1.75, 4.75, 0.25, fill=tint("#C9A36B", 0.85), width=1.1)
        c.rounded_rect(x - 1.35, 4.75, x + 1.35, 5.35, 0.08, fill=tint("#C9A36B", 0.4), width=1.1)
        c.polygon([(x - 1.6, 2.6), (x + 1.6, 2.6), (x + 1.6, 3.8), (x - 1.6, 3.8)], fill="white", color=COUNT, width=0.8)
        c.text((x, 3.2), STRUT + r"\textit{" + name + "}")
        c.text((x, 1.25), STRUT + "found in it:", color="mutedtext")
        c.label((x, 0.6), rf"\mathrm{{{plus[0]}^{{{plus[1]}}}}},\ \mathrm{{{minus[0]}^{{{minus[1]}}}}}", pos="center", color=MARK)
