"""B2, Chapter 7, fig:cit-two-on-four. The join of citrate synthase in four pictures, with the arrows of the pairs."""

from _b2_07 import COA, FULL, LABEL, SMALL, Canvas, figure, mol, molecules, page, say, thick

H = 3.55
JOIN = molecules.mechanism("mechanisms/citrate-synthase-join.yaml")


def state(c, k, x, y, bond=0.6):
    trial = Canvas()
    molecules.state(trial, JOIN, k, (0, 0), bond=bond)
    x0, x1, y0, y1 = trial.bbox()
    d = molecules.state(c, JOIN, k, (x - (x0 + x1) / 2, y - (y0 + y1) / 2), bond=bond)
    s = JOIN.states[k - 1]
    end = d.atom(s.index[23] + 1)
    c.text(tuple(end), r"\strut " + COA, pos="right", gap=1)
    return d, s


@figure("b2-07-two-on-four", size=(FULL, H), kind="mechanism",
        alt="Four pictures with curved arrows. One: a carboxylate of the enzyme takes an H plus from the CH3 of acetyl coenzyme A, and the pair makes a C=C. Two: the enol gives its pair to the C=O of oxaloacetate. Three: the two are joined by a new thick bond, and the old oxygen of the C=O has a minus sign. Four: water has come, and citrate and coenzyme A with its H are apart.")
def draw(c):
    page(c, FULL, H)
    c.segment((6.73, 0.3), (6.73, 8.8), color="#D5D9DE", width=0.8)
    c.segment((0.2, 4.55), (13.2, 4.55), color="#D5D9DE", width=0.8)
    d, s = state(c, 1, 3.2, 6.8, 0.72)
    say(c, 0.2, 8.65, "1. An H⁺ goes to the enzyme.".replace("H⁺", r"$\mathrm{H^+}$"), "right")
    say(c, float(d.atom(s.index[20] + 1)[0]) + 0.35, 5.5, "enzyme", color="mutedtext", size=SMALL)
    d, s = state(c, 2, 9.9, 6.55, 0.7)
    say(c, 6.95, 8.65, "2. The pair attacks the C=O.", "right")
    say(c, 9.2, 5.0, "oxaloacetate", "right", "mutedtext", SMALL)
    d, s = state(c, 3, 3.3, 2.15, 0.74)
    thick(c, d, s.index[4] + 1, s.index[9] + 1)
    say(c, 0.2, 4.1, "3. Two and four are joined.", "right")
    d = mol(c, "citrate-chain", 9.6, 2.1, bond=0.74)
    thick(c, d, 4, 5)
    say(c, 6.95, 4.1, "4. Water has cut off the sulfur.", "right")
    say(c, 13.2, 2.6, COA + "−SH", "left")
    say(c, 9.6, 0.3, "citrate", color="mutedtext", size=SMALL)
    assert LABEL
