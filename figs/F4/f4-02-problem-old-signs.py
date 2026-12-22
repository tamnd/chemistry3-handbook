"""F4, Chapter 2, fig:sym-problem-old-signs. Seven compounds in the signs of Dalton, after the list to plate 4 of his book of 1808."""

from _f4_signs import STRUT, page, row

from chb.figlib import FULL, figure

H, N, C, O = "hydrogen", "nitrogen", "carbon", "oxygen"
SEVEN = ((("water",), (H, O)), (("ammonia",), (N, H)), (("nitrous gas",), (N, O)), (("olefiant gas",), (C, H)),
         (("carbonic oxide",), (C, O)), (("nitrous oxide",), (N, O, N)), (("carbonic acid",), (O, C, O)))


@figure("f4-02-problem-old-signs", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A key with four circles: with a dot hydrogen, with an upright line nitrogen, black carbon, empty oxygen. Below, seven compounds. "
            "Water: hydrogen and oxygen. Ammonia: nitrogen and hydrogen. Nitrous gas: nitrogen and oxygen. Olefiant gas: carbon and "
            "hydrogen. Carbonic oxide: carbon and oxygen. Nitrous oxide: two nitrogens and an oxygen. Carbonic acid: a carbon and two oxygens.")
def problem_old_signs(c):
    page(c, FULL, 1.75)
    for k, name in enumerate((H, N, C, O)):
        row(c, 1.7 + 2.95 * k, 4.0, (name,), r=0.24)
        c.text((2.05 + 2.95 * k, 4.0), STRUT + name, pos="right", gap=0, color="mutedtext")
    c.segment((0.2, 3.5), (13.26, 3.5), color="light", width=0.8)
    x = 0.0
    for k, ((name,), signs) in enumerate(SEVEN):
        w = 1.78 if len(signs) == 2 else 2.25
        m = x + w / 2 + 0.03
        c.text((m, 2.95), rf"\textbf{{{k + 1}}}", size="footnotesize")
        row(c, m, 2.0, signs, r=0.33)
        a, _, b = name.partition(" ")
        c.text((m, 1.1), STRUT + a)
        c.text((m, 0.62), STRUT + b)
        x += w
