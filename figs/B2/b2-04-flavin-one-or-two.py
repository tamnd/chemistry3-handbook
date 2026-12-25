"""B2, Chapter 4, fig:nad-flavin-states. The three states of a flavin."""

from _b2_04 import ELECTRON, electron, mol, page, rest, say, tint
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-flavin-one-or-two", size=(FULL, H), kind="structure",
        alt="Three drawings of the three rings of a flavin, with R at the upper nitrogen atom. Left the empty form. An arrow with an electron and a "
            "hydrogen ion leads to the state in the middle, which has one more hydrogen at the lower nitrogen atom and one lonely electron. A second "
            "arrow of the same kind leads to the full form with a hydrogen at both nitrogen atoms. Below them are square trays with no, one and two "
            "blue dots.")
def draw(c):
    page(c, FULL, H)
    xs = (2.15, 6.73, 11.3)
    for k, (name, x) in enumerate(zip(("lumiflavin", "lumiflavin-neutral-radical", "dihydrolumiflavin"), xs, strict=True)):
        d = mol(c, name, x, 4.35, 0.5)
        rest(c, d, 15)
        c.rounded_rect(x - 0.35, 1.35, x + 0.35, 2.05, 0.08, fill=tint(ELECTRON, 0.86) if k else "white", color=ELECTRON, width=1.4)
        for u in ((), (0,), (-0.14, 0.14))[k]:
            electron(c, x + u, 1.7)
        say(c, x, 0.9, ("empty, FAD", "half full", r"full, $\mathrm{FADH_2}$")[k])
    for a, b in zip(xs, xs[1:], strict=False):
        c.arrow((a + 0.9, 1.7), (b - 0.9, 1.7), width=1.1)
        say(c, (a + b) / 2, 2.05, r"$\mathrm{e^-} + \mathrm{H^+}$", color=ELECTRON)
