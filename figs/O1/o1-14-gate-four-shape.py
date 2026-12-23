"""O1, Chapter 14, fig:map-bite. The ion of 4-bromobutan-1-ol, bent so that its oxygen atom stands behind the carbon atom."""

from _o1_14 import page, state, step, words

from chb.figlib import FULL, figure, models, molecules

H = 2.1
# calculated: MMFF94 with O to C at 2.83 angstroms and the angle O-C-Br near 172 degrees, rdkit 2026.09.3
XYZ = [[-1.845, 0.875, 0.027], [-1.626, -0.352, 0.466], [-0.438, -0.909, -0.347], [0.915, -0.279, -0.003], [0.954, 1.238, -0.165],
       [2.867, 1.753, -0.222], [-2.43, -1.094, 0.34], [-1.363, -0.5, 1.525], [-0.361, -1.987, -0.145], [-0.621, -0.821, -1.428],
       [1.188, -0.539, 1.028], [1.667, -0.755, -0.645], [0.543, 1.785, 0.686], [0.55, 1.585, -1.119]]


@figure("o1-14-gate-four-shape", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="On the left a model of the ion: the chain of four carbon atoms is bent like a horseshoe, and the red oxygen atom at "
            "one end stands behind the carbon atom that holds the brown bromine atom, nearly in one line with their bond, and a broken line joins the two. On the "
            "right the same step with two curved arrows: a pair goes from oxygen to this carbon atom, and the pair of the "
            "line to bromine goes to bromine. A ring of five atoms and a bromide ion are made.")
def gate_four(c):
    page(c, FULL, H)
    models.molecule(c, molecules.structure("structures/4-bromobutan-1-olate.yaml"), turn=0, tilt=10, scale=0.85, at=(3.0, 2.35), xyz=XYZ)
    o, near = (models._place(XYZ[k], 0, 10, (3.0, 2.35), 0.85)[0] for k in (0, 4))
    c.segment(o + 0.13 * (near - o), near - 0.14 * (near - o), color="accent", width=1.2, dash="dashed")
    words(c, 3.7, 0.35, "oxygen, carbon and bromine nearly in one line", "mutedtext")
    m = step("bromobutanolate-closes")
    d, _ = state(c, m, 1, 6.6, 2.7, bond=0.68)
    x = d.box[2] + 0.35
    c.path([(x, 2.7), (x + 0.9, 2.7)], width=0.8, arrow="->")
    state(c, m, 2, x + 1.3, 2.7, bond=0.68)
