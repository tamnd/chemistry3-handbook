"""O1, Chapter 10, fig:alk-heat-ladder. Six heats of hydrogenation from zero, from the table of heats of formation."""

from _o1_10 import GREY, HEAT, LOW, mid, page, tint, words

from chb.figlib import FULL, figure

H, X0, UNIT, STEP = 2.75, 5.6, 0.0455, 0.98
SIX = [("ethene", "ethene", "ethene"), ("propene", "propene", "propene"), ("but-1-ene", "but-1-ene", "but-1-ene"),
       ("(Z)-but-2-ene", "2z-but-2-ene", r"(\textit{Z})-but-2-ene"), ("2-methylpropene", "2-methylpropene", "2-methylpropene"),
       ("(E)-but-2-ene", "2e-but-2-ene", r"(\textit{E})-but-2-ene")]
assert [HEAT[k] for k, *_ in SIX] == sorted(HEAT[k] for k, *_ in SIX)


@figure("o1-10-heat-ladder", size=(FULL, H), kind="graph",
        alt="Six bars from zero, in kilojoules per mole: ethene 136.4, propene 125.1, but-1-ene 125.0, (Z)-but-2-ene 117.9, 2-methylpropene 116.3 and "
            "(E)-but-2-ene 114.8. Each bar has the formula of the alkene beside it.")
def ladder(c):
    page(c, FULL, H)
    top = 6.75
    for k, (name, record, show) in enumerate(SIX):
        y, e = top - STEP * (k + 0.5), -HEAT[name]
        mid(c, record, 1.0, y, bond=0.5)
        words(c, 5.4, y, show, pos="left")
        c.rounded_rect(X0, y - 0.27, X0 + UNIT * e, y + 0.27, 0.02, fill=tint(LOW, 0.65), color=LOW, width=0.6)
        words(c, X0 + UNIT * e + 0.15, y, f"{e:.1f}", pos="right")
    c.segment((X0, top - 6 * STEP), (X0, top), width=0.6)
    for e in (0, 50, 100):
        c.tick((X0 + UNIT * e, top - 6 * STEP), direction=(0, 1))
        c.text((X0 + UNIT * e, top - 6 * STEP), str(e), pos="below", gap=3)
    c.segment((X0, top - 6 * STEP), (X0 + UNIT * 145, top - 6 * STEP), width=0.6)
    words(c, X0 + UNIT * 128, top - 6 * STEP - 0.36, "kJ/mol", GREY)
