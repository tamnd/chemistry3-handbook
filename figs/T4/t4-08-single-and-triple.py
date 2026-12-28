"""T4, Chapter 8: what is in 100 kg of each of the two superphosphates"""

from _t4_08 import chem, GREY, GYPSUM_INK, P_IN_OXIDE, page, PHOSPHATE_INK, SALT_OF_PHOSPHATE, says, SINGLE, SULFATE, tint, TRIPLE, words

from chb.figlib import FULL, figure

H = 2.5


@figure("t4-08-single-and-triple", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two long bars for 100 kg of each powder, if it were pure. Single: 44 kg of phosphate salt and 56 kg of calcium sulfate, with 24.9 kg counted as P2O5, which is 10.9 kg of phosphorus. Triple: 100 kg of phosphate salt, with 56.3 kg counted as P2O5, which is 24.6 kg of phosphorus.")
def f(c):
    page(c, FULL, H)
    salt = 3 * SALT_OF_PHOSPHATE / (3 * SALT_OF_PHOSPHATE + 7 * SULFATE)
    x0, wide = 2.3, 7.4
    words(c, x0 + wide / 2, 5.95, "100 kg of the powder")
    words(c, 11.65, 5.95, "phosphorus in it")
    for y, name, part, share in ((4.2, "single", salt, SINGLE), (1.9, "triple", 1.0, TRIPLE)):
        words(c, 1.15, y + 0.45, name)
        c.polygon([(x0, y), (x0 + wide * part, y), (x0 + wide * part, y + 0.9), (x0, y + 0.9)], fill=tint(PHOSPHATE_INK, 0.72), color=PHOSPHATE_INK, width=1.1)
        words(c, x0 + wide * part / 2, y + 0.45, f"{100 * part:.0f} kg of the phosphate")
        if part < 1:
            c.polygon([(x0 + wide * part, y), (x0 + wide, y), (x0 + wide, y + 0.9), (x0 + wide * part, y + 0.9)], fill=tint(GYPSUM_INK, 0.78), color=GYPSUM_INK, width=1.1)
            words(c, x0 + wide * (1 + part) / 2, y + 0.45, f"{100 - 100 * part:.0f} kg of calcium sulfate")
        phos = 100 * share * P_IN_OXIDE
        w = 0.1 * phos
        c.polygon([(10.4, y), (10.4 + w, y), (10.4 + w, y + 0.9), (10.4, y + 0.9)], fill=PHOSPHATE_INK, color=PHOSPHATE_INK)
        words(c, 10.4, y - 0.35, f"{phos:.1f} kg", pos="right", colour=PHOSPHATE_INK)
        words(c, x0, y - 0.35, rf"on the label at most {100 * share:.1f} \% of $\mathrm{{P_2O_5}}$", pos="right", colour=GREY)
    says(c, 13.3, 0.35, "computed for pure powders")
