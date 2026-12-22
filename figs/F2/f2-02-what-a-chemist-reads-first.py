"""F2, Chapter 2, fig:lbl-five-questions. The label of undiluted acetic acid with the five things that answer five questions."""

from _f2_label import card, left, number, pictures

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-what-a-chemist-reads-first", size=(FULL, 2.2), kind="drawing",
        alt="The label of the laboratory bottle, with numbers from 1 to 5 at the name, the strength, the two pictures, the word Danger and "
            "the two statements. Beside it stand five questions: what is it, how strong is it, which kinds of harm, which signal word, what "
            "exactly can it do.")
def reads_first(c):
    c.view(0, 13.4, 0, 5.5)
    card(c, 0.5, 0.1, 6.9, 5.35)
    left(c, 1.0, 4.85, "Acetic acid", size="Large")
    left(c, 1.0, 4.2, "undiluted", size="normalsize")
    left(c, 3.4, 4.2, "1 L, CAS 64-19-7", color="muted")
    pictures(c, 0.9, 3.0, 0.75, ["GHS02", "GHS05"])
    left(c, 4.95, 3.0, "Danger", size="Large")
    left(c, 1.0, 1.8, ["Flammable liquid and vapour.", "Causes severe skin burns", "and eye damage."])
    left(c, 1.0, 0.42, "Supplier: name, address, telephone", color="muted")
    for p, n in (((0.5, 4.85), 1), ((0.5, 4.2), 2), ((0.5, 3.0), 3), ((4.65, 3.0), 4), ((0.5, 1.4), 5)):
        number(c, p, n)
    asks = ["What is it?", "How strong is it?", "Which kinds of harm can it do?", "Danger or Warning?", "What can it do to me, in words?"]
    for i, q in enumerate(asks):
        y = 4.85 - 0.95 * i
        number(c, (7.9, y), i + 1)
        left(c, 8.3, y, q, size="normalsize")
