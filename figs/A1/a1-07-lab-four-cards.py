"""A1, Chapter 7, fig:edt-lab-cards. Four of the twelve cards of the lab on paper: two metals, a pH and a helper."""

from _a1_07 import AL, CA, EDGE, STRUT, ZN, logk, metal, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

METALS = (("Ca", "Ca^2+", CA, ("$-2.8$", "4.3", "10.3", "10.7")), ("Zn", "Zn^2+", ZN, ("3.0", "10.1", "ammonia", "not used")))
PHS = (2, 5, 10, 12)
for m, _, _, row in METALS:
    assert all(w.strip("$") == f"{logk(m, p):.1f}" for w, p in zip(row, PHS, strict=True) if w[-2].isdigit() or w[-1].isdigit() or "$" in w)


@figure("a1-07-lab-four-cards", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four cards. Calcium: minus 2.8 at pH 2, 4.3 at pH 5, 10.3 at pH 10, 10.7 at pH 12. Zinc: 3.0 at pH 2, 10.1 at pH 5, with ammonia at pH 10, not used at pH 12. The third card says pH 5. The fourth card says: mask that hides aluminium.")
def cards(c):
    page(c, FULL, 2.1)
    for k in range(4):
        x0, colour = 0.15 + 3.32 * k, (CA, ZN, "#475569", AL)[k]
        c.rounded_rect(x0, 0.25, x0 + 3.1, 5.05, 0.18, color=EDGE, width=1.1, fill="white")
        c.polygon([(x0 + 0.12, 3.95), (x0 + 2.98, 3.95), (x0 + 2.98, 4.9), (x0 + 0.12, 4.9)], fill=tint(colour, 0.86), color=None)
        x = x0 + 1.55
        if k < 2:
            _, ion, ink, row = METALS[k]
            c.label((x, 4.42), ch.tex(ion), pos="center", gap=0, color=ink, size="normalsize")
            for i, (p, w) in enumerate(zip(PHS, row, strict=True)):
                y = 3.4 - 0.8 * i
                c.text((x0 + 0.3, y), STRUT + f"pH {p}", pos="right", gap=0, color="mutedtext")
                c.text((x0 + 2.8, y), STRUT + w, pos="left", gap=0)
                if i:
                    c.segment((x0 + 0.25, y + 0.4), (x0 + 2.85, y + 0.4), color=EDGE, width=0.5)
        else:
            c.text((x, 4.42), STRUT + ("pH card" if k == 2 else "helper"), color=colour)
    c.text((0.15 + 3.32 * 2 + 1.55, 2.2), STRUT + "pH 5")
    x = 0.15 + 3.32 * 3 + 1.55
    c.circle((x, 3.0), 0.42, n=40, fill=tint(AL, 0.9), color="#6B7280", width=2.6)
    metal(c, x, 3.0, "Al", 0.2)
    c.text((x, 1.75), STRUT + "mask that hides")
    c.text((x, 1.2), STRUT + "aluminium")
