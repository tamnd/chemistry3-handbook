"""O2, Chapter 13, fig:sug-fructose. The five forms of fructose in heavy water at 20 °C, in percent."""

from _o2_13 import ALPHA, BETA, CENTRE, page, say, tint

from chb.figlib import FULL, figure

H = 2.3
FORMS = (("β, ring of six", 68.2, BETA), ("β, ring of five", 22.4, BETA), ("α, ring of five", 6.2, ALPHA), ("α, ring of six", 2.7, ALPHA), ("open chain", 0.5, CENTRE))


@figure("o2-13-fructose-has-four", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five bars for the forms of fructose: β ring of six 68.2 %, β ring of five 22.4 %, α ring of five 6.2 %, α ring of six 2.7 %, open chain 0.5 %.")
def fructose(c):
    page(c, FULL, H)
    for n, (name, share, colour) in enumerate(FORMS):
        y, x = 5.2 - 1.08 * n, 3.3
        say(c, x - 0.2, y, name, pos="left")
        c.polygon([(x, y - 0.33), (x + 0.118 * share, y - 0.33), (x + 0.118 * share, y + 0.33), (x, y + 0.33)], color=colour, width=0.8,
                  fill=tint(colour, 0.35 if "six" in name or "open" in name else 0.7))
        say(c, x + 0.118 * share + 0.15, y, rf"{share}\,\%", pos="right")
    c.segment((3.3, 0.4), (3.3, 5.65), color="ink", width=0.9)
