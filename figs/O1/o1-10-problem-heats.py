"""O1, Chapter 10, fig:alk-problem-heats. The heats of the chapter as marks on one line, with an unknown one."""

from _o1_10 import ALKENES, GREY, HEAT, HIGH, LOW, page, words

from chb.figlib import FULL, figure

H, X0, UNIT = 2.05, 2.6, 10.4 / 34
UNKNOWN = 118.6
SHOWN = ["ethene", "propene", "but-1-ene", "(Z)-but-2-ene", "2-methylpropene", "(E)-but-2-ene", "2,3-dimethylbut-2-ene"]
assert all(-HEAT[k] != UNKNOWN for k in SHOWN)


@figure("o1-10-problem-heats", size=(FULL, H), kind="graph",
        alt="A scale from 106 to 140 kilojoules per mole with one row for each number of alkyl groups. None: ethene 136.4. One: propene 125.1 and but-1-ene 125.0, one mark on "
            "the other. Two: (Z)-but-2-ene 117.9, 2-methylpropene 116.3 and (E)-but-2-ene 114.8. Three: empty. Four: 2,3-dimethylbut-2-ene 107.5. A dashed line with a "
            "question mark goes through all rows at 118.6.")
def heats(c):
    page(c, FULL, H)
    base, dy = 0.95, 0.68

    def at(e):
        return X0 + UNIT * (e - 106)

    words(c, 1.0, base + 5.35 * dy, "alkyl groups", GREY)
    for n in range(5):
        y = base + (4.5 - n) * dy
        words(c, 1.0, y, str(n))
        c.segment((X0, y), (at(140), y), color="light", width=0.5)
    for k in SHOWN:
        c.circle((at(-HEAT[k]), base + (4.5 - ALKENES[k][2]) * dy), 0.09, fill=LOW, color=LOW, width=0.4)
    c.segment((at(UNKNOWN), base), (at(UNKNOWN), base + 4.95 * dy), color=HIGH, width=1.1, dash="dashed")
    words(c, at(UNKNOWN), base + 5.35 * dy, "?", HIGH)
    c.segment((X0, base), (at(140), base), width=0.6)
    for e in range(110, 141, 10):
        c.tick((at(e), base), direction=(0, 1))
        c.text((at(e), base), str(e), pos="below", gap=3)
    words(c, at(135), base - 0.38, "kJ/mol", GREY)
