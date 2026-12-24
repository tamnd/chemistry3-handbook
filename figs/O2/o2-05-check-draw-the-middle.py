"""O2, Chapter 5, fig:acy-check-middle. Three acyl compounds, each with its partner, and an empty place for the middle."""

from _o2_05 import general, page, panel, shape, way, words

from chb.figlib import FULL, figure

H = 3.4


@figure("o2-05-check-draw-the-middle", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows, each with an acyl compound, its partner, an arrow and an empty frame. A: phenyl acetate and a hydroxide ion. B: benzoic anhydride and ethanol. C: "
            "ethyl propanoate and ammonia. The frame is for the middle that you draw.")
def draw_it(c):
    page(c, FULL, H)
    rows = (("A", "phenyl-acetate", "[OH-:1]", {1: (0, 0)}, "phenyl acetate", "hydroxide", 1),
            ("B", "benzoic-anhydride", "[OH:1][CH2:2][CH3:3]", {1: (0, 0), 2: (0.866, 0.5), 3: (1.732, 0)}, "benzoic anhydride", "ethanol", 1),
            ("C", "ethyl-propanoate", "[NH3:1]", {1: (0, 0)}, "ethyl propanoate", "ammonia", 1))
    for k, (letter, name, partner, xy, said, by, n) in enumerate(rows):
        y = 7.2 - 2.85 * k
        words(c, 0.35, y + 0.75, r"\textbf{" + letter + "}")
        shape(c, name, 2.75, y + 0.15, bond=0.5)
        words(c, 2.75, y - 1.05, said, "muted")
        words(c, 5.2, y, "+")
        general(c, partner, xy, 5.75, y, pairs=(n,), bond=0.7, h={1: "left"} if "CH2" in partner else {1: "right"})
        words(c, 6.5, y - 1.05, by, "muted")
        way(c, 7.75, y, 0.9)
        panel(c, 9.0, y - 1.15, 13.3, y + 1.25, "muted", 1.0, dash="dashed")
