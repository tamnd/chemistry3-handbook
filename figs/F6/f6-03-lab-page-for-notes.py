"""F6, Chapter 3, fig:scp-lab-page. Invented notes for one cup, with the letters done, seen, thought. The last line has two letters."""

from _f6_03 import KINDS, WIDE, canvas, figure, key, letter, page

NOTES = (("D", "One spoon of juice into cup 4, and stirred."), ("S", "The juice turned blue green."), ("T", "There is an alkali in it."), ("ST", "It is bluer than cup 3, so the soda did it."))


@figure("f6-03-lab-page-for-notes", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="A page with four invented notes on cup 4. D: One spoon of juice into cup 4, and stirred. S: The juice turned blue green. T: There is an alkali in it. S and T: It is bluer than cup 3, so the soda did it.")
def notes(c):
    canvas(c, WIDE, 1.75)
    at = page(c, 1.4, 0.75, 10.7, 4.35, [words for _, words in NOTES], "invented notes, cup 4", [(k, KINDS[kind[0]][0]) for k, (kind, _) in enumerate(NOTES, 1)], lead=0.56)
    for k, (kind, _) in enumerate(NOTES, 1):
        for i, one in enumerate(reversed(kind)):
            letter(c, 1.0 - 0.5 * i, at[k], one)
    key(c, 2.6, 0.3)
