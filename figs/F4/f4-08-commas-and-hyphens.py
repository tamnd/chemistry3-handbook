"""F4, Chapter 8, fig:chn-commas. Where a comma, a hyphen or nothing stands in a name."""

from _f4_chain import CHAIN, COUNT, MINUS, SIDE, name_of, page

from chb.figlib import FULL, figure, molecules

NAME = "4-ethyl-2,2-dimethylheptane"
assert name_of(molecules.structure("structures/4-ethyl-2-2-dimethylheptane.yaml")) == NAME
W = 0.42                         # the room of one letter, in cm


def kind(k):
    """What stands between two signs of the name: a comma between two numbers, a hyphen between a number and a letter."""
    a, b = NAME[k - 1], NAME[k + 1]
    return (a.isdigit(), b.isdigit())


assert all(kind(k) == (True, True) for k, ch in enumerate(NAME) if ch == ",")
assert all(kind(k)[0] != kind(k)[1] for k, ch in enumerate(NAME) if ch == "-")


@figure("f4-08-commas-and-hyphens", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="The name 4-ethyl-2,2-dimethylheptane, letter by letter. Lines lead from the comma to the words number and number, from the three "
            "hyphens to the words number and letter, and from the place between methyl and heptane to the words no gap between words.")
def commas_and_hyphens(c):
    page(c, FULL, 1.9)
    x0 = 1.27
    for k, ch in enumerate(NAME):
        x = x0 + W * k
        colour = {",": MINUS, "-": COUNT}.get(ch, CHAIN if k >= NAME.index("hept") else SIDE if ch.isalpha() else "ink")
        if ch in ",-":
            c.rounded_rect(x - 0.19, 2.45, x + 0.19, 3.15, 0.06, width=0.9, fill="white", color=colour)
        c.text((x, 2.8), rf"\strut \large \texttt{{{ch}}}", color=colour)
    comma = x0 + W * NAME.index(",")
    c.segment((comma, 3.15), (comma, 3.75), color=MINUS, width=0.9)
    c.text((comma, 4.0), r"\strut a comma between two numbers", color=MINUS)
    marks = [x0 + W * k for k, ch in enumerate(NAME) if ch == "-"]
    for x in marks:
        c.segment((x, 2.45), (x, 1.55), color=COUNT, width=0.9)
    c.segment((marks[0], 1.55), (marks[-1], 1.55), color=COUNT, width=0.9)
    c.text(((marks[0] + marks[-1]) / 2, 1.2), r"\strut a hyphen between a number and a letter", color=COUNT)
    joint = x0 + W * (NAME.index("hept") - 0.5)
    c.arrow((joint, 1.35), (joint, 2.4), color=CHAIN, width=0.9)
    c.text((joint, 0.75), r"\strut nothing between two words", color=CHAIN)
