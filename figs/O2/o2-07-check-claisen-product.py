"""O2, Chapter 7, fig:ald-check-claisen. Three esters that meet themselves."""

from _o2_07 import FULL, chain, fields, figure, page, panel, say, tag

H = 1.4


@figure("o2-07-check-claisen-product", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields with one ethyl ester each. A: ethyl acetate with a CH3 beside the C=O. B: ethyl propanoate with a CH2 there. C: ethyl 2-methylpropanoate with a CH there that carries two methyl groups. Et is an ethyl group.")
def draw(c):
    page(c, FULL, H)
    for b, letter, text, name in zip(fields(c, 2.54 * H, 1, 3), "ABC", ("C C(=O) O Et", "C C C(=O) O Et", "C C(C) C(=O) O Et"),
                                     ("ethyl acetate", "ethyl propanoate", "ethyl 2-methylpropanoate"), strict=True):
        panel(c, *b)
        tag(c, letter, b[0] + 0.35, b[3] - 0.38)
        chain(c, text, (b[0] + b[2]) / 2 + 0.1, 1.85, 0.76)
        say(c, (b[0] + b[2]) / 2, 0.38, name)
