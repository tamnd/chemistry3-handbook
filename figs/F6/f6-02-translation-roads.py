"""F6, Chapter 2, fig:alc-roads. Four languages and the roads between them, much simplified, and the road of the word alchemy."""

from _f6_02 import FULL, GREY, INK, SOURCE, card, figure, page, say

PLACES = {"Greek": (0.1, "from Egypt and", "the Greek world"), "Syriac": (3.5, "Christians", "in the east"), "Arabic": (6.9, "Baghdad", ""), "Latin": (10.3, "Spain", "")}


@figure("f6-02-translation-roads", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Four boxes from left to right: Greek, Syriac, Arabic, Latin. One arrow goes from Greek over Syriac to Arabic, another one straight from Greek to Arabic, both mostly in the eighth and ninth centuries. "
            "A last arrow goes from Arabic to Latin in Spain in the twelfth century. Below the word: Greek or Egyptian, then al-kimiya, then alchimia.")
def roads(c):
    page(c, FULL, 2.45)
    for name, (x, one, two) in PLACES.items():
        card(c, x, 2.35, x + 2.95, 4.15, SOURCE, 0.93, 1.1)
        say(c, x + 1.47, 3.75, r"\textbf{" + name + "}", color=SOURCE)
        say(c, x + 1.47, 3.2, [one, two] if two else one)
    for a, b in ((3.07, 3.47), (6.47, 6.87), (9.87, 10.27)):
        c.segment((a, 3.25), (b, 3.25), color=INK, width=1.3, arrow="->")
    c.path([(1.6, 4.17), (1.6, 4.95), (8.0, 4.95), (8.0, 4.19)], color=INK, width=1.3, arrow="->")
    say(c, 4.8, 5.25, "straight, or over Syriac: mostly 700 to 900", color=GREY)
    say(c, 10.1, 4.6, "about 1100 to 1200", pos="right", color=GREY)
    say(c, 0.1, 1.7, "the road of one word:", pos="right", color=GREY)
    for x, words in ((1.57, ["a Greek or an", "Egyptian word"]), (8.37, r"\textit{al-kimiya}"), (11.77, r"\textit{alchimia}")):
        say(c, x, 1.1 if isinstance(words, list) else 0.9, words)
    for a, b in ((3.0, 7.2), (9.5, 10.8)):
        c.segment((a, 0.9), (b, 0.9), color=GREY, width=1.0, arrow="->")
