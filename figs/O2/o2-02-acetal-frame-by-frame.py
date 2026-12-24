"""O2, Chapter 2, fig:add-seven-frames. From ethanal to its acetal with ethanol in seven steps. The arrows are those of the record. The moving figure
is interactive/acetal-steps."""

from _o2_02 import FULL, TRAFFIC, card, corner, figure, move, page, record, say, st, word

M = record("ethanal-and-ethanol-in-acid")
H = 3.6
STEPS = ("proton on", "A", "proton off", "proton on", "L", "A", "proton off", "")


@figure("o2-02-acetal-frame-by-frame", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Eight fields in two rows with the word acid. 1: the oxygen atom of ethanal takes a proton from an ethanol molecule with one more proton. 2: move A, ethanol gives a pair "
            "to the carbon atom. 3: another ethanol molecule takes a proton away. 4: the OH group of the hemiacetal takes a proton. 5: move L, the oxygen atom of the OR group gives "
            "a pair and water leaves. 6: move A, a second ethanol molecule gives a pair to the carbon atom. 7: a proton goes off. 8: the acetal and an ethanol molecule with one "
            "more proton.")
def seven(c):
    page(c, FULL, H)
    w, h = 3.31, 4.3
    for k in range(8):
        x0, y0 = 0.05 + 3.363 * (k % 4), 4.55 if k < 4 else 0.05
        card(c, x0, y0, x0 + w, y0 + h)
        st(c, M, k + 1, x0 + w / 2, y0 + 1.85, bond=0.62)
        c.text((x0 + 0.12, y0 + h - 0.3), r"\textbf{" + str(k + 1) + "}" if k < 7 else r"\strut the acetal", pos="right", gap=0)
        t = STEPS[k]
        if len(t) == 1:
            move(c, t, x0 + 0.62, y0 + h - 0.3, 0.2)
        elif t:
            say(c, x0 + 0.42, y0 + h - 0.3, t, pos="right", colour=TRAFFIC)
        corner(c, x0 + w - 0.05, y0 + h - 0.05, "acid")
