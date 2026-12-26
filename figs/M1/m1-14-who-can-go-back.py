"""M1, Chapter 14: five plastics and their way back to the monomer."""

from _m1_14 import page, sheet

from chb.figlib import FULL, figure

H = 1.75


@figure("m1-14-who-can-go-back", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table. PET: cut and swap at each ester; only this bond opens; needs more energy than melting. Nylon 6: back into its ring; "
             "the ring is nearly as good; needs a catalyst. Polylactide: back into its ring; a low ceiling; opens in a hot melt too. Acrylic "
             "glass: a zip, unit by unit; crowded units; the monomer must be cleaned. Polyethylene: none; nothing; all bonds are alike.")
def who(c):
    page(c, FULL, H)
    sheet(c, 0.2, 4.15, (2.3, 3.6, 3.4, 3.75), [
        ("plastic", "way back", "what drives it", "what stands against it"),
        ("PET", "cut and swap at each ester", "only this bond opens", "more energy than melting"),
        ("nylon 6", "back into its ring", "ring nearly as good", "it needs a catalyst"),
        ("polylactide", "back into its ring", "a low ceiling", "opens in a hot melt too"),
        ("acrylic glass", "a zip, unit by unit", "crowded units", "monomer must be cleaned"),
        ("polyethylene", "none", "nothing", "all bonds are alike"),
    ], high=0.64)
