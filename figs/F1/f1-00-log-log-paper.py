"""F1, Papers, fig:f1-log-log-paper. Three decades along the bottom and two up the side, with the same length for a decade."""

from _f1_00 import places

from chb.figlib import FULL, figure

ALT = ("Empty double logarithmic paper with three decades along the bottom and two up the side. In each decade the lines crowd "
       "together toward the next power of ten.")


def look(at, number):
    """The colour and the width of a line, and its label."""
    lead = number / 10**int(at + 1e-9)
    whole = abs(lead - round(lead)) < 1e-6
    strong = abs(lead - 1) < 1e-6
    label = f"{lead:.0f}" if strong or abs(lead - 2) < 1e-6 or abs(lead - 5) < 1e-6 else ""
    return "muted" if whole else "light", 0.8 if strong else 0.45 if whole else 0.3, label


@figure("f1-00-log-log-paper", size=(FULL, 3.6), aspect="equal", kind="graph", alt=ALT)
def paper(c):
    for at, number in places(3):
        color, width, label = look(at, number)
        c.segment((at, 0), (at, 2), color=color, width=width)
        if label:
            c.label((at, 0), label, pos="below", size="small", tick=True)
    for at, number in places(2):
        color, width, label = look(at, number)
        c.segment((0, at), (3, at), color=color, width=width)
        if label:
            c.label((0, at), label, pos="left", size="small", tick=True)
