"""F4, Chapter 13, fig:wor-e-numbers. Five E numbers and the substances behind them."""

from _f4_skel import skeleton
from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib import elements as el

COLOURS = "real"
S = molecules.structure
CARDS = (("E 300", "ascorbic acid", "keeps food", "fresh"), ("E 330", "citric acid", "makes food", "sour"),
         ("E 500(ii)", "sodium hydrogen-", "carbonate, lets", "dough rise"), ("E 941", "nitrogen", "takes the place", "of air"),
         ("E 948", "oxygen", "also a gas", "in packages"))


@figure("f4-13-e-numbers", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Five cards. E 300: the skeletal formula of ascorbic acid, keeps food fresh. E 330: citric acid, makes food sour. E 500(ii): "
            "a sodium ion and a hydrogencarbonate ion, lets dough rise. E 941: nitrogen, two N with a triple bond, takes the place of air. "
            "E 948: oxygen, two O with a double bond, also a gas in packages.")
def e_numbers(c):
    page(c, FULL, 1.9)
    c.fixed = 1.0
    mid, x = [], 0.05
    for (code, *words), w in zip(CARDS, (3.25, 2.7, 2.7, 2.2, 2.0), strict=True):
        c.rounded_rect(x, 0.05, x + w, 4.75, 0.12, width=0.8, fill="white", color="muted")
        c.rounded_rect(x, 4.05, x + w, 4.75, 0.12, width=0.8, fill=tint(COUNT, 0.86), color=COUNT)
        c.text((x + w / 2, 4.4), STRUT + rf"\textbf{{{code}}}", color=COUNT)
        for k, line in enumerate(words):
            c.text((x + w / 2, 1.27 - 0.42 * k), STRUT + line, color=MARK if k == 0 else "ink")
        mid.append(x + w / 2)
        x += w + 0.1
    skeleton(c, S("structures/ascorbic-acid.yaml"), (mid[0], 2.75), 0.42)
    skeleton(c, S("structures/citric-acid.yaml"), (mid[1], 2.75), 0.42)
    c.label((mid[2], 3.6), r"\mathrm{Na^{+}}", pos="center", color=MARK)
    skeleton(c, S("structures/hydrogencarbonate.yaml"), (mid[2], 2.5), 0.62)
    for k, (sign, lines) in enumerate((("N", (-0.09, 0, 0.09)), ("O", (-0.06, 0.06)))):
        u = mid[3 + k]
        c.label((u - 0.5, 2.7), rf"\mathrm{{{sign}}}", pos="center", color=el.word_colour(sign))
        c.label((u + 0.5, 2.7), rf"\mathrm{{{sign}}}", pos="center", color=el.word_colour(sign))
        for d in lines:
            c.segment((u - 0.27, 2.7 + d), (u + 0.27, 2.7 + d), width=0.9)
