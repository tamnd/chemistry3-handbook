"""O3, Chapter 1: opening three books."""

from _o3_01 import GREY, MODELS, page, record, tag, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-opening-three-books", size=(FULL, 2.95), aspect="auto", kind="mechanism",
        alt="Three open books, A, B and C, with the first curved arrows for ethyl ethanoate and hydroxide. In A the hydroxide comes "
            "to the carbon atom of the C=O. In B it comes to the CH2 group from behind. In C it takes a proton from the CH3 group. "
            "Under each row stand the same rate law, k times ester times hydroxide, and the same products, ethanoate and ethanol.")
def opening_three_books(c):
    page(c, FULL, 2.95)
    for k, (letter, name, bond) in enumerate((("A", "hydroxide-and-ethyl-acetate", 0.6), ("B", "hydroxide-and-the-ethyl-group", 0.6), ("C", "hydroxide-takes-a-proton-of-ethyl-acetate", 0.52))):
        x0, x1 = 0.12 + 4.48 * k, 4.42 + 4.48 * k
        ink = MODELS[letter]
        c.rounded_rect(x0, 0.15, x1, 7.3, 0.1, fill=tint(ink, 0.55), color=ink, width=1.2)
        for s in (0.14, 0.08, 0.0):
            c.rounded_rect(x0 + 0.12, 0.3 + s, x1 - 0.12, 7.15, 0.06, fill="white", color=GREY, width=0.5)
        tag(c, letter, x0 + 0.55, 6.7)
        words(c, x0 + 0.95, 6.7, "One reaction", pos="right")
        record(c, name, 1, x0 + 0.14, 4.7, wide=x1 - x0 - 0.28, bond=bond)
        c.segment((x0 + 0.4, 2.75), (x1 - 0.4, 2.75), color="muted", width=0.5)
        words(c, (x0 + x1) / 2, 2.3, "$r = k\\,[\\mathrm{ester}][\\mathrm{HO^-}]$")
        words(c, (x0 + x1) / 2, 1.5, "ethanoate and ethanol")
        words(c, (x0 + x1) / 2, 0.85, f"p. {(214, 371, 88)[k]}", "mutedtext")
