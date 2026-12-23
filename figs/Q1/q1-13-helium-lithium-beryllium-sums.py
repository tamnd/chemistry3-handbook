"""Q1, Chapter 13, fig:scf-helium-lithium-beryllium. One square for each term in the energy of three atoms."""
from _q1_13 import BACK, FULL, GAIN, KINETIC, POTENTIAL, bar, electron, num, page, rows

from chb.figlib import figure


@figure("q1-13-helium-lithium-beryllium-sums", size=(FULL, 2.9), kind="drawing",
        alt="Three columns for helium, lithium and beryllium, with their electrons in 1s and 2s. The rows hold one square for each term. h: two, three and four squares. J: one, three and six. K: none, one and two. "
            "The energies are minus 2.8616, minus 7.4327 and minus 14.5730 hartree.")
def squares(c):
    page(c, FULL, 2.9)
    t = {}
    for row in rows("terms.csv"):
        t.setdefault(row["atom"], {})[row["quantity"]] = float(row["value_hartree"])
    electrons = {"He": ((True, False), ()), "Li": ((True, False), (True,)), "Be": ((True, False), (True, False))}
    y_of = {"h": 3.95, "J": 2.85, "K": 1.75}
    for name, y, colour in (("h", y_of["h"], POTENTIAL), ("J", y_of["J"], KINETIC), ("K", y_of["K"], GAIN)):
        c.label((0.65, y), ("{-}" if name == "K" else "") + name, pos="center", color=colour)
    c.text((0.65, 0.65), "sum")
    for x0, atom, word in ((1.6, "He", "helium"), (5.4, "Li", "lithium"), (9.2, "Be", "beryllium")):
        v, (inner, outer) = t[atom], electrons[atom]
        c.rounded_rect(x0, 0.15, x0 + 3.6, 7.2, 0.15, color="light", width=0.8, layer=BACK)
        c.text((x0 + 0.95, 6.1), word)
        for y, spins, name in ((5.35, inner, "1s"), (6.35, outer, "2s")):
            c.segment((x0 + 2.05, y), (x0 + 2.95, y), color="ink", width=1.0)
            c.text((x0 + 3.25, y), name, color="muted", size="footnotesize", tick=True)
            for i, up in enumerate(spins):
                electron(c, x0 + 2.33 + 0.34 * i, y + 0.22, up=up)
        n = len(inner) + len(outer)
        terms = {"h": ["h1"] * len(inner) + ["h2"] * len(outer), "J": ["J11"] + ["J12"] * (2 * len(outer)) + ["J22"] * (len(outer) == 2), "K": ["K12"] * len(outer)}
        assert len(terms["h"]) == n and len(terms["J"]) == n * (n - 1) // 2
        total = sum(v[q] for q in terms["h"] + terms["J"]) - sum(v[q] for q in terms["K"])
        assert abs(total - v["E"]) < 1e-4
        for kind, colour in (("h", POTENTIAL), ("J", KINETIC), ("K", GAIN)):
            for i, q in enumerate(terms[kind]):
                x = x0 + 0.3 + 0.52 * i
                bar(c, x, y_of[kind] - 0.22, x + 0.44, y_of[kind] + 0.22, colour, k={"11": 0.45, "12": 0.7, "22": 0.88, "1": 0.45, "2": 0.88}[q[1:]])
            if not terms[kind]:
                c.text((x0 + 0.3, y_of[kind]), "none", pos="right", gap=0, color="muted")
        c.segment((x0 + 0.25, 1.2), (x0 + 3.35, 1.2), color="muted", width=0.6)
        c.text((x0 + 1.8, 0.65), f"${num(v['E'])}" + r"\ E_\mathrm{h}$")
