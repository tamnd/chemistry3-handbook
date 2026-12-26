"""O3, Chapter 11, fig:ipr-marked-oxygen. A leaving group with a marked oxygen atom turns in the pair."""

from _o3_11 import GREY, OUT, RICH, STRUT, UNDER, ion, page, tint, words
from chb.figlib import FULL, figure


@figure("o3-11-marked-oxygen-in-the-pair", size=(FULL, 2.1), kind="drawing",
        alt="Four drawings with arrows between them. The carbon part is bonded to the marked oxygen, 18 O, of a leaving group. The bond opens to a pair. The anion turns. The bond closes with the other oxygen atom, and the marked one points away.")
def views(c):
    page(c, FULL, 2.1)
    y = 2.75
    for k, (t, turn, bond) in enumerate((("the bond", 0, True), ("the pair", 0, False), ("the anion turns", 1, False), ("closed again", 1, True))):
        x = 0.7 + 3.4 * k
        ion(c, x, y, "R" if bond else "R^{+}", 0 if bond else 1, 0.42)
        g = (x + (1.75 if bond else 1.95), y)
        near, far = (g[0] - 0.72, y), (g[0] + 0.35, y + 0.95)
        marked, plain_one = (near, far) if not turn else (far, near)
        for q in (near, far):
            c.segment(g, q, color="ink", width=1.5, layer=UNDER)
        if bond:
            c.segment((x, y), near, color="ink", width=1.8, layer=UNDER)
        c.circle(g, 0.3, fill=tint(GREY, 0.8), color=GREY, width=0.9)
        c.circle(plain_one, 0.3, fill="white", color=OUT, width=1.1)
        c.text(plain_one, "O", color=OUT)
        c.circle(marked, 0.3, fill=OUT, color=OUT, width=1.1)
        c.text(marked, r"\textbf{O}", color="white")
        c.text((marked[0] + (0.05 if not turn else -0.55), marked[1] + (0.5 if not turn else 0.1)), "18", size="footnotesize", color=OUT)
        if not bond:
            c.text((g[0] + 0.42, y - 0.3), "$-$", color=RICH)
        c.text((x + 0.9, 4.75), STRUT + t)
        if k < 3:
            c.arrow((x + 1.15, 1.25), (x + 2.35, 1.25), color="ink", width=1.0)
    words(c, 0.2, 0.45, "full disc: the marked oxygen, ¹⁸O".replace("¹⁸O", r"$^{18}\mathrm{O}$"), "mutedtext", "footnotesize")
