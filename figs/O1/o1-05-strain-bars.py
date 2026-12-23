"""O1, Chapter 5, fig:trn-strain-bars. The strain of the rings from three to eight carbon atoms for each CH2 group."""

from _o1_05r import CENTRE, DEAR, STRAIN, page, ph, tint, words

from chb.figlib import WIDE, figure

H = 2.35
EACH = {n: s / n for n, s in STRAIN.items()}
assert [round(v + 1e-9, 1) for v in EACH.values()] == [38.5, 27.4, 5.4, 0.2, 3.9, 4.9]


@figure("o1-05-strain-bars", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Bars of the strain for each CH2 group in kilojoules per mole: 38.5 for the ring of three, 27.4 for four, 5.4 for five, 0.2 for "
            "six, 3.9 for seven and 4.9 for eight.")
def strain_bars(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 6), (0, 45), box=(1.2, 1.15, 10.4, 5.2))
    f.axes("", "", xticks=[], yticks=(0, 10, 20, 30, 40), over=0.0)
    c.text(f(6, 45) + (-2.6, -0.2), r"strain for one CH\textsubscript{2}, in kJ/mol")
    for k, (n, v) in enumerate(EACH.items()):
        ink = DEAR if v > 10 else CENTRE
        c.polygon([f(k + 0.25, 0), f(k + 0.75, 0), f(k + 0.75, v), f(k + 0.25, v)], fill=tint(ink, 0.7), color=ink, width=0.9)
        c.text(f(k + 0.5, v) + (0, 0.28), f"{v + 1e-9:.1f}")
        words(c, f(k + 0.5, 0)[0], 0.82, str(n))
    words(c, 5.8, 0.3, "carbon atoms in the ring")
