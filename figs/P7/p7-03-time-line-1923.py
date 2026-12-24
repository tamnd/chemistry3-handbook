"""P7, Chapter 3, fig:com-time-line-1923. From Arrhenius to the cloud that moves."""

from _p7 import STRUT, page

from chb.figlib import FULL, figure

LINES = ((1887, -1, 0.0, "Arrhenius:", "salts are ions"), (1907, 1, 0.0, "Lewis: activity,", "a number without a picture"),
         (1923, -1, -1.0, "Debye and Hückel:", "the ion cloud"), (1927, 1, 0.0, "Onsager:", "the cloud brakes the ion"),
         (1928, -1, 1.3, "Debye and Falkenhagen:", "too fast for the cloud"))


@figure("p7-03-time-line-1923", size=(FULL, 1.75), kind="drawing",
        alt="A line of years from 1880 to 1930 with five dots. 1887, Arrhenius: salts are ions. 1907, Lewis: activity. 1923, Debye and Hückel: the "
            "ion cloud. 1927, Onsager: the cloud brakes the ion. 1928, Debye and Falkenhagen: too fast for the cloud.")
def years(c):
    page(c, FULL, 1.75)
    y = 2.2

    def at(year):
        return 0.6 + 11.2 * (year - 1880) / 50
    c.segment((0.3, y), (12.4, y), width=1.0, arrow="->")
    for year in range(1880, 1931, 10):
        c.segment((at(year), y - 0.09), (at(year), y + 0.09), width=0.7)
    for year in (1880, 1900):
        c.text((at(year), y - 0.34), STRUT + str(year), color="muted")
    for year, up, off, one, two in LINES:
        x = at(year)
        c.circle((x, y), 0.09 if year != 1923 else 0.14, color="accent", fill="accent")
        c.segment((x, y + 0.15 * up), (x + off, y + 0.62 * up), width=0.6, color="muted")
        for k, words in enumerate((str(year), one, two) if up < 0 else (two, one, str(year))):
            c.text((x + off, y + up * 0.85 - 0.42 * k if up < 0 else y + 0.85 + 0.42 * k), STRUT + words, color="accent" if words == str(year) else "ink")
