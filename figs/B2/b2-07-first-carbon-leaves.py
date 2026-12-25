"""B2, Chapter 7, fig:cit-first-carbon. Pyruvate loses its carboxylate, fills a tray, and leaves its acetyl group on sulfur."""

from _b2_07 import COA, ELECTRON, FULL, LABEL, SULFUR, bend, figure, mol, page, ring, say, tray

H = 2.35


@figure("b2-07-first-carbon-leaves", size=(FULL, H), kind="structure",
        alt="Left pyruvate, with a ring around the carbon atom of its carboxylate. A long arrow goes to the right, to acetyl coenzyme A. Above the arrow an empty tray comes in and a full tray goes out. Below the arrow coenzyme A comes in and carbon dioxide goes out.")
def draw(c):
    page(c, FULL, H)
    y = 3.0
    d = mol(c, "pyruvate", 1.9, y, bond=0.85)
    ring(c, d.atom(4), 0.3, LABEL, 1.5)
    mol(c, "s-methyl-ethanethioate", 11.0, y, bond=0.85, coa=5)
    c.arrow((3.9, y), (9.0, y), width=1.4)
    tray(c, 4.9, y + 1.55, False)
    tray(c, 7.9, y + 1.55, True)
    bend(c, (5.0, y + 1.0 - 0.25), (7.8, y + 0.75), -0.42, ELECTRON, 1.3)
    say(c, 4.8, y - 1.35, COA + "−SH", color=SULFUR)
    say(c, 7.9, y - 1.35, r"$\mathrm{CO_2}$", color=LABEL)
    bend(c, (4.9, y - 1.0), (7.8, y - 1.0), 0.42, "ink", 1.2)
    say(c, 1.9, 0.7, "pyruvate, 3 C")
    say(c, 11.1, 0.7, "acetyl−CoA, 2 C on sulfur")
    say(c, 6.35, 0.7, "three enzymes in one machine", color="mutedtext")
