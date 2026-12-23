"""F1, Papers, fig:f1-semi-log-paper. Equal steps along the bottom, three decades up the side."""

from _f1_00 import places

from chb.figlib import FULL, figure

ALT = ("Empty semi-logarithmic paper. The lines across the page stand at equal steps. The lines up the page crowd together three "
       "times, once in each decade, and the numbers 1, 2 and 5 stand beside each decade.")


@figure("f1-00-semi-log-paper", size=(FULL, 3.6), aspect="auto", kind="graph", alt=ALT)
def paper(c):
    for k in range(51):
        c.segment((k / 5, 0), (k / 5, 3), color="muted" if k % 5 == 0 else "light", width=0.6 if k % 5 == 0 else 0.3)
    for at, number in places(3):
        lead = number / 10**int(at + 1e-9)
        whole = abs(lead - round(lead)) < 1e-6
        strong = abs(lead - 1) < 1e-6
        c.segment((0, at), (10, at), color="muted" if whole else "light", width=0.8 if strong else 0.45 if whole else 0.3)
        if strong or abs(lead - 2) < 1e-6 or abs(lead - 5) < 1e-6:
            c.label((0, at), f"{lead:.0f}", pos="left", size="small", tick=True)
    c.view(-0.45, 10.05, -0.05, 3.06)
