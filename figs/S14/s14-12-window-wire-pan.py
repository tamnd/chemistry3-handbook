"""S14, Chapter 12, fig:des-window-wire-pan. Four jobs, what each one asks for, and the structure that can do it."""

from _s14_12 import badge, page, table

from chb.figlib import FULL, figure

ROWS = (("window pane", ("lets light through,", "stands rain"), "giant", "a net without order", ("metal: stops", "the light")),
        ("glowing wire", ("conducts and", "stays solid at 2,500 °C"), "metallic", "a metal: tungsten", ("copper: melts", "at 1,083 °C")),
        ("pan", ("carries heat fast,", "bends and does not snap"), "metallic", "a metal", ("salt: brittle,", "and it dissolves")),
        ("handle", ("carries little heat,", "keeps its form"), "molecular", "long molecules", ("metal: burns", "the hand")))


def lines(words):
    def draw(c, x, y):
        for k, t in enumerate(words):
            c.text((x, y + 0.2 - 0.4 * k), r"\strut " + t, pos="center", size="footnotesize")
    return draw


def kind(name, word):
    def draw(c, x, y):
        badge(c, x, y + 0.2, name, 0.56, 0.36)
        c.text((x, y - 0.24), r"\strut " + word, pos="center", size="footnotesize")
    return draw


@figure("s14-12-window-wire-pan", size=(FULL, 2.25), kind="drawing",
        alt="A table with four jobs. A window pane lets light through and stands rain: a net without order. A glowing wire conducts and stays solid at 2500 degrees: the metal tungsten. "
            "A pan carries heat and bends: a metal. A handle carries little heat: long molecules. The last column names what would fail.")
def jobs(c):
    page(c, FULL, 2.25)
    rows = [[job, lines(must), kind(k, word), lines(fails)] for job, must, k, word, fails in ROWS]
    table(c, 0.1, 5.6, [2.45, 4.3, 3.51, 3.0], rows, ["the job", "what it must do", "structure", "what would fail"], 1.22, 0.55)
