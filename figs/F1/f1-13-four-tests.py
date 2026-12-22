"""F1, Chapter 13, fig:num-four-tests. The four tests of a computed number, what each finds and what it lets pass."""

from _f1_13 import FOURTH, MINUS, PLUS, ROOT

from chb.figlib import FULL, figure

ROWS = ((ROOT, "the sum", "add up what|must stay the same", "a piece that is lost|or counted twice", "a step that|is too long"),
        (MINUS, "half the step", "do the run|a second time", "a step that|is too long", "a wrong rule"),
        (FOURTH, "a known case", "switch a part off|until a formula fits", "a wrong rule", "faults in the part|that is switched off"),
        (PLUS, "a second way", "other method,|other person", "a habit of yours,|or of the program", "what both ways|have left out"))


@figure("f1-13-four-tests", size=(FULL, 2.9), kind="drawing",
        alt="A table with four rows. The sum: add up what must stay the same; it finds a piece that is lost or counted twice, and it does not see a step that is too long. "
            "Half the step: do the run a second time; it finds a step that is too long, and it does not see a wrong rule. "
            "A known case: switch a part off until a formula fits; it finds a wrong rule, and it does not see faults in the part that is switched off. "
            "A second way: another method and another person; it finds a habit of yours or of the program, and it does not see what both ways have left out.")
def four_tests(c):
    for x, words in ((0.5, "test"), (4.6, "you do this"), (10.2, "it finds"), (15.8, "it does not see")):
        c.text((x, 8.0), words, pos="right", gap=0)
    for i, (col, name, do, finds, misses) in enumerate(ROWS):
        y = 6.6 - 1.75 * i
        c.polygon([(0, y - 0.72), (0.22, y - 0.72), (0.22, y + 0.72), (0, y + 0.72)], fill=col, color="none", width=0)
        c.path([(0, y + 0.875), (20.6, y + 0.875)], width=0.4, color="muted")
        c.text((0.5, y), name, pos="right", gap=0, color=col)
        for x, words in ((4.6, do), (10.2, finds), (15.8, misses)):
            lines = words.split("|")
            for k, w in enumerate(lines):
                c.text((x, y + 0.29 * (len(lines) - 1) - 0.58 * k), w, pos="right", gap=0)
    c.view(-0.2, 20.8, 0.4, 8.5)
