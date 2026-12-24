"""O2, Chapter 5, fig:acy-summary. The ladder with the group that leaves and the half-life in water of pH 7."""

from _o2_05 import OUT, YEAR, page, seconds, short, words

from chb.figlib import FULL, figure, tint

H = 3.5
STEPS = (("acid chloride", "acid chloride", r"$\mathrm{Cl^-}$", None), ("anhydride", "anhydride", r"$\mathrm{RCOO^-}$", None), ("thioester", "thioester", r"$\mathrm{RS^-}$", None),
         ("ester", "ester", r"$\mathrm{RO^-}$", ("ethyl acetate", 2.0, "2 years")), ("amide", "amide", r"$\mathrm{H_2N^-}$", ("acetamide", 3950, "3,950 years")),
         ("carboxylate", "carboxylate", "none", None))


@figure("o2-05-summary-the-ladder", size=(FULL, H), aspect="auto", kind="structure",
        alt="A table with six rows, each a little further to the right, like a ladder: acid chloride, anhydride, thioester, ester, amide, carboxylate. Columns: the formula with R, the group "
            "that leaves, and the half-life in water of pH 7. Ester has 2 years for ethyl acetate, amide has 3,950 years for acetamide, the other four have the word open.")
def ladder(c):
    page(c, FULL, H)
    dy = 1.33
    words(c, 7.2, 8.62, "what leaves", OUT)
    words(c, 10.9, 8.62, "half gone in water of pH 7", "accent")
    for k, (kind, name, leaves, time) in enumerate(STEPS):
        y = 7.0 - dy * k
        x = 0.1 + 0.32 * k
        c.polygon([(x, y), (13.35, y), (13.35, y + dy - 0.1), (x, y + dy - 0.1)], fill=tint("accent", 0.95 - 0.055 * k), color=None, layer=0)
        c.segment((x, y), (13.35, y), color="ink", width=1.1)
        words(c, x + 0.2, y + 0.6, name, pos="right")
        short(c, kind, 3.9 + 0.12 * k, y + 0.62, OUT, bond=0.5)
        words(c, 7.2, y + 0.6, leaves, OUT)
        if time:
            who, years, said = time
            assert abs(seconds(who) / YEAR / years - 1) < 0.02, (who, seconds(who) / YEAR)
            words(c, 9.7, y + 0.6, said, "accent")
            words(c, 12.1, y + 0.6, who, "muted")
        else:
            words(c, 9.7, y + 0.6, "open", "muted")
