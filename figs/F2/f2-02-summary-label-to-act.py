"""F2, Chapter 2, fig:lbl-label-to-act. The way from a label to an action, in six steps."""

from _f2_ghs import pictogram
from _f2_label import MARK, card, left, number, tint

from chb.figlib import FULL, figure

COLOURS = "real"
STEPS = (("name and strength", "what is in it?", "Acetic acid,", "undiluted"), ("pictures", "which kinds of harm?", "", ""), ("one word", "how severe, in its kind?", "Danger", ""),
         ("sentences", "what can happen?", "Flammable liquid", "and vapour"), ("data sheet", "which numbers?", "Section 9:", "flash point 39 °C"),
         ("your own sheet", "what do I do here?", "room 20 °C, no", "hot plate near"))


@figure("f2-02-summary-label-to-act", size=(FULL, 2.75), kind="map",
        alt="Six boxes with arrows from one to the next. 1 name and strength: acetic acid, undiluted. 2 pictures: flame and corrosion. 3 one word: Danger. "
            "4 sentences: Flammable liquid and vapour. 5 data sheet: Section 9, flash point 39 °C. 6 your own sheet: room 20 °C, no hot plate near.")
def label_to_act(c):
    c.view(0, 13.4, 0, 6.95)
    for i, (head, ask, a, b) in enumerate(STEPS):
        x, y = 0.05 + 4.6 * (i % 3), 3.75 - 3.65 * (i // 3)
        card(c, x, y, x + 4.1, y + 3.1, fill=tint(MARK, 0.88) if i < 5 else tint("#0F766E", 0.8), color=MARK if i < 5 else "#0F766E")
        number(c, (x + 0.42, y + 2.65), i + 1)
        left(c, x + 0.8, y + 2.65, head, size="normalsize")
        left(c, x + 0.25, y + 2.08, ask, color="muted")
        if i == 1:
            pictogram(c, x + 1.2, y + 0.9, 0.75, "GHS02")
            pictogram(c, x + 2.85, y + 0.9, 0.75, "GHS05")
        else:
            left(c, x + 0.25, y + (1.25 if b else 1.0), a, size="normalsize")
            left(c, x + 0.25, y + 0.72, b, size="normalsize")
        if i % 3 < 2:
            c.arrow((x + 4.13, y + 1.55), (x + 4.57, y + 1.55), width=1.4)
    c.polyline([(11.3, 3.7), (11.3, 3.42), (2.1, 3.42)], width=1.2)
    c.arrow((2.1, 3.42), (2.1, 3.22), width=1.2)
