"""F5, Preface, fig:f5-two-desks. One measurement, and two folders a year later. Everything in it is invented."""

from _f5_00 import CHOSEN, LOST, STRUT, tint
from _f5_13 import BAD, GOOD, RAW, arrow, mid, page, person, row, say, screen, sheet

from chb.figlib import FULL, figure


@figure("f5-00-two-desks", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two people at two desks, each with a screen. On the left screen lie a file, a program and a card; one typed line gives 0.47. On the right screen lie three sheets with the names final, final2 and final_new, and three numbers "
            "below them: 0.47, 0.52 and 0.44, with a question mark.")
def desks(c):
    page(c, FULL, 2.75)
    for x0, ink in ((0.1, GOOD), (6.9, LOST)):
        c.polygon([(x0, 0.75), (x0 + 6.4, 0.75), (x0 + 6.4, 1.0), (x0, 1.0)], fill="#E3D5C0", color="ink", width=0.9)
        person(c, x0 + 1.05, 1.0, 2.7, color=CHOSEN if ink == GOOD else LOST)
        screen(c, x0 + 2.35, 1.62, x0 + 6.25, 5.6)
    for m, kind, words in ((3.15, "raw", "file"), (4.35, "written", "program"), (5.6, "written", "card")):
        sheet(c, m - 0.4, 4.22, 0.8, 1.05, kind=kind, rows=4)
        c.text((m, 3.82), STRUT + words, size="small")
    c.segment((2.65, 3.4), (6.2, 3.4), color="muted", width=0.7)
    row(c, 2.75, 2.95, "$ go run .", color=RAW)
    arrow(c, (3.2, 2.62), (3.2, 2.18), color=GOOD)
    say(c, 3.5, 2.12, r"\textbf{0.47}", color=GOOD, size="large")
    for m, name, value in ((9.76, "final", "0.47"), (10.88, "final2", "0.52"), (12.32, "final_new", "0.44")):
        sheet(c, m - 0.4, 4.22, 0.8, 1.05, kind="bad", fill=tint(LOST, 0.9), rows=4)
        c.text((m, 3.82), STRUT + r"\texttt{" + name.replace("_", r"\_") + "}", size="footnotesize")
        arrow(c, (m, 3.5), (m, 3.05), color=LOST)
        c.text((m, 2.75), STRUT + value, color=BAD)
    c.text((11.2, 2.05), STRUT + r"\textbf{?}", color=BAD, size="Large")
    mid(c, 3.3, 0.35, "one line, one number", color=GOOD)
    mid(c, 10.1, 0.35, "three names, three numbers", color=LOST)
    mid(c, 3.3, 6.35, "She opens her folder.")
    mid(c, 10.1, 6.35, "He opens his.")
