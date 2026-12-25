"""O3, Chapter 4, fig:sup-which-base. Bases and acids on one upright ruler of DMSO."""

from _o3_04 import IN, OUT, ladder, page, pka, show, upright, words

from chb.figlib import FULL, figure

H = 3.55
BASES = (("acetate", "acetic acid"), ("phenoxide", "phenol"), ("methoxide", "methanol"), ("hydroxide", "water"), (r"\textit{tert}-butoxide", "tert-butanol"),
         ("amide ion", "ammonia"))
ACIDS = ("benzenethiol", "benzoic acid", "fluorene", "acetone", "phenylacetylene", "acetonitrile", "toluene")


@figure("o3-04-which-base-is-enough", size=(FULL, H), kind="graph",
        alt="One upright ruler of pKa in DMSO from 8 to 44. On the left the bases: acetate 12.6, phenoxide 18.0, methoxide 29.0, hydroxide 31.4, tert-butoxide 32.2, amide "
            "ion 41. On the right the acids: benzenethiol 10.3, benzoic acid 11.1, fluorene 22.6, acetone 26.5, phenylacetylene 28.8, acetonitrile 31.3, toluene 43.")
def ruler_of_dmso(c):
    page(c, FULL, H)
    at = upright(c, 6.73, 0.5, 8.0, 8, 44, (), r"$\mathrm{p}K_\mathrm{a}$(DMSO)")
    for v in (10, 20, 30, 40):
        c.segment((6.63, at(v)), (6.83, at(v)), color="ink", width=0.8)
        words(c, 6.52, at(v), f"${v}$", "mutedtext", "left")
    words(c, 2.8, 8.5, "bases, at the number of their acid", IN)
    words(c, 10.3, 8.5, "acids", OUT)
    ladder(c, 4.75, 5.75, at, [(f"{b}  {pka(a, 'dmso'):.1f}", pka(a, "dmso"), IN) for b, a in BASES], side="left", least=0.46)
    ladder(c, 6.96, 7.96, at, [(f"{pka(a, 'dmso'):.1f}  {show(a)}", pka(a, "dmso"), OUT) for a in ACIDS], side="right", least=0.46)
