"""F4, Chapter 9, fig:grp-from-the-end. The four questions to a name, asked from its end."""

from _f4_groups import COUNT, KINDS, MARK, page
from _f4_tags import STRUT, tag

from chb.figlib import FULL, figure, molecules

TAGS = (("4-hydroxy", 3.2, KINDS["alcohol"].colour, 4, "what else is on it?", "an OH at 4"),
        ("pent", 3.0, MARK, 2, "how long a chain?", "five carbons"),
        ("-2-en", 3.1, COUNT, 3, "which bonds?", "a double bond at 2"),
        ("oic acid", 3.0, KINDS["acid"].colour, 1, "which group won?", "an acid"))


@figure("f4-09-read-from-the-end", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="The name 4-hydroxypent-2-enoic acid in four tags. A long arrow above it runs from right to left. Under the tags "
            "stand four questions with their answers, numbered from the right: 1, which group: an acid. 2, how long a chain: "
            "five carbons. 3, which bonds: a double bond at 2. 4, what else: an OH at 4.")
def read_from_the_end(c):
    page(c, FULL, 1.9)
    x, y = 0.6, 2.4
    c.arrow((12.9, 4.05), (0.6, 4.05), color="#475569", width=1.6)
    c.text((6.73, 4.4), STRUT + "ask in this direction", size="footnotesize", color="mutedtext")
    for words, w, colour, number, question, answer in TAGS:
        tag(c, x, y, r"\textbf{" + words + "}", w, colour, h=0.85)
        c.text((x + w / 2, 1.9), STRUT + rf"\textbf{{{number}}}", color=colour)
        c.text((x + w / 2, 1.35), STRUT + question, size="footnotesize", color="mutedtext")
        c.text((x + w / 2, 0.85), STRUT + answer, size="footnotesize", color=colour)
        x += w
