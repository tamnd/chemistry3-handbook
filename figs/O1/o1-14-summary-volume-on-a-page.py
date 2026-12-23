"""O1, Chapter 14, fig:map-summary. The five gates, with a key drawing and one thing to look for in each row."""

import numpy as np
from _o1_14 import GATES, INKS, mol, page, ring, state, step, tint, words

from chb.figlib import FULL, figure

H = 3.55
LOOK = (("lone pairs, a minus sign,", "the second line of C=C"),
        ("a proton first, then carbon", "with a group that can leave"),
        (r"a weaker base than before, ", "a cation with neighbours"),
        ("free from behind, exactly", "opposite, five or six in a ring"),
        ("shares and not verdicts;", "warmth helps loss of HX"))


@figure("o1-14-summary-volume-on-a-page", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five rows, one for each gate. Electrons: ethoxide and an alkene, look for lone pairs, a minus sign, the second line "
            "of C=C. Places: 4-bromobutan-1-ol with two rings, 1 round the hydrogen atom of the OH group and 2 round the "
            "carbon atom beside bromine, look for a proton first, then carbon with a group that can leave. Charges: a chloride "
            "ion and the tertiary cation, look for a weaker base than before and a cation with neighbours. Shape: hydroxide "
            "comes to chloromethane from behind and chloride goes, look for a way that is free from behind, for bonds exactly "
            "opposite, and for five or six atoms in a ring. Hill: two passes of different height, look for shares and not "
            "verdicts; warmth helps the loss of HX.")
def on_a_page(c):
    page(c, FULL, H)
    for k, gate in enumerate(GATES):
        y = 8.1 - 1.78 * k
        ink = INKS[k % len(INKS)]
        c.rounded_rect(0.15, y - 0.36, 2.75, y + 0.36, 0.12, fill=tint(ink, 0.88), color=ink, width=1.0)
        words(c, 1.45, y, gate, ink)
        for i, t in enumerate(LOOK[k]):
            words(c, 8.3, y + 0.24 - 0.48 * i, t.strip(), "ink", "right")
        if k < 4:
            c.segment((0.15, y - 0.89), (13.2, y - 0.89), color="light", width=0.5)
    y = 8.1
    a = mol(c, "ethoxide", 3.4, y, 0.72)
    words(c, a.box[2] + 0.45, y, "or", "mutedtext")
    mol(c, "but-1-ene", a.box[2] + 0.95, y, 0.72)
    y -= 1.78
    a = mol(c, "4-bromobutan-1-ol", 3.5, y - 0.15, 0.72)
    o, t = a.atom(1), a.atom(5)
    for p, n, up in ((o, "1", 0.55), (t, "2", 0.55)):
        ring(c, (p[0] + (0.1 if n == "1" else 0), p[1]), 0.36)
        words(c, p[0], p[1] + up, n, "accent")
    y -= 1.78
    a = mol(c, "chloride", 3.5, y, 0.72)
    words(c, a.box[2] + 0.55, y, "and", "mutedtext")
    mol(c, "2-methylpropan-2-ylium", a.box[2] + 1.2, y, 0.72)
    y -= 1.78
    state(c, step("hydroxide-and-chloromethane"), 1, 3.5, y, bond=0.85)
    y -= 1.78
    t = np.linspace(0, 1, 60)
    for x1, high, end, colour in ((3.6, 1.1, -0.15, INKS[0]), (7.3, 0.75, -0.3, INKS[1])):
        e = end * (1 - np.cos(np.pi * t)) / 2
        pts = list(zip(5.45 + (x1 - 5.45) * t, y - 0.35 + e + high * np.sin(np.pi * t) ** 2, strict=True))
        c.path(pts, color=colour, width=1.5)
