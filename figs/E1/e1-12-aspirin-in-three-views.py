"""E1, Chapter 12, fig:pil-three-views. A tablet of aspirin: what you see, what the molecule does, and its formula with the piece that stays."""

from _e1_12 import ACTIVE, block, tint

from chb.figlib import FULL, figure, molecules, style
from chb.figlib import chem as ch

W, H = 4.36, 5.0


@figure("e1-12-aspirin-in-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of one tablet of aspirin. What you see: a white disc. What the particles do: a molecule comes to the tunnel of an enzyme, and a small dark piece of it stays there. "
            "What the symbols say: the formula C9H8O4 of the molecule, with the piece of two carbon atoms and one oxygen atom in colour.")
def three(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    see.circle((W / 2, 2.85), 1.25, color="ink", width=1.1, fill="white")
    see.circle((W / 2, 2.85), 1.08, color="muted", width=0.5)
    see.text((W / 2, 0.8), "a white disc", pos="center", color="mutedtext")
    see.text((W / 2, 0.38), "with starch in it", pos="center", color="mutedtext")
    blue = tint("#8FA9BD", 0.35)
    block(do, 0.25, 1.7, 1.55, 4.6, color="ink", width=0.9, fill=blue)
    block(do, 2.55, 1.7, 4.11, 4.6, color="ink", width=0.9, fill=blue)
    block(do, 0.25, 3.9, 4.11, 4.6, color=None, fill=blue)
    do.path([(1.55, 1.7), (1.55, 3.9), (2.55, 3.9), (2.55, 1.7)], color="ink", width=0.9)
    do.path([(0.25, 3.8), (0.25, 4.6), (4.11, 4.6), (4.11, 3.8)], color="ink", width=0.9)
    do.circle((2.2, 2.85), 0.3, color="ink", width=0.8, fill=ACTIVE)
    do.segment((2.5, 2.85), (2.75, 2.85), color="ink", width=2.0)
    do.arrow((1.75, 1.1), (2.0, 2.35), color=ACTIVE, width=1.3)
    do.text((W / 2, 0.8), "a small piece stays", pos="center", color="mutedtext")
    do.text((W / 2, 0.38), "in the tunnel", pos="center", color="mutedtext")
    mol = molecules.structure("structures/aspirin.yaml")
    assert mol.record["formula"] == "C9H8O4"
    molecules.skeletal(symbols, mol, (3.55, 2.35), bond=0.62, highlight=(1, 2, 3))
    symbols.label((W / 2, 0.6), r"\mathrm{C_9H_8O_4}", pos="center")
    symbols.fixed = 0
