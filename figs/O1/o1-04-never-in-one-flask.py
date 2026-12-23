"""O1, Chapter 4, fig:psh-one-flask. What one flask can hold at one time, and what it cannot."""

from math import log10

from _o1 import POOR, RICH
from _o1_04 import bubble, cross, page, words
from _o1_numbers import constant

from chb.figlib import FULL, figure

H = 2.0


@figure("o1-04-never-in-one-flask", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two boxes with a cross between them. A flask with acid: the oxonium ion, a protonated alcohol, a carbon atom "
            "with a plus sign, and water, alcohol and chloride. A flask with a strong base: hydroxide, an alkoxide ion, the amide "
            "ion, and alcohol and ammonia. Below: oxonium and hydroxide give water with K of 10 to the 14, and oxonium and "
            "the amide ion give water and ammonia with K of 10 to the 35.")
def never_in_one_flask(c):
    page(c, FULL, H)
    bubble(c, 0.4, 2.3, 5.5, 4.6, ["", ""], RICH)
    bubble(c, 7.9, 2.3, 13.0, 4.6, ["", ""], POOR)
    words(c, 2.95, 4.25, "a flask with acid")
    words(c, 10.45, 4.25, "a flask with a strong base")
    c.label((2.95, 3.55), r"\mathrm{H_3O^+\quad ROH_2^+\quad R_3C^+}", pos="center")
    c.label((10.45, 3.55), r"\mathrm{OH^-\quad RO^-\quad NH_2^-}", pos="center")
    words(c, 2.95, 2.8, "and water, ROH, $\\mathrm{Cl^-}$")
    words(c, 10.45, 2.8, "and ROH, $\\mathrm{NH_3}$")
    cross(c, 6.7, 3.45, 0.35)
    one, two = (round(log10(constant("oxonium", k))) for k in ("water", "ammonia"))
    c.label((6.7, 1.45), rf"\mathrm{{H_3O^+ + OH^-\ \rightarrow\ 2\,H_2O}}\qquad K = 10^{{{one}}}", pos="center")
    c.label((6.7, 0.65), rf"\mathrm{{H_3O^+ + NH_2^-\ \rightarrow\ H_2O + NH_3}}\qquad K = 10^{{{two}}}", pos="center")
