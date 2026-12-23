"""S14, Chapter 12, fig:des-test-that-could-fail. A claim, a test and the line "I am wrong if", for the wire of a lamp."""

from _s14_12 import COLOUR, MARK, box, link, page

from chb.figlib import FULL, figure


@figure("s14-12-test-that-could-fail", size=(FULL, 2.1), kind="map",
        alt="Three boxes in a row. I say: a tungsten wire can glow at 2500 degrees. The test: a laboratory weighs it, lets it glow, and weighs it again. I am wrong if it gets lighter or breaks. Two arrows go "
            "down: in air it burns, so the plan was wrong and the air must go. In argon it glows for months, so the plan may stay.")
def test(c):
    page(c, FULL, 2.1)
    a = box(c, 2.15, 4.15, 4.1, 1.75, "", MARK)
    b = box(c, 6.73, 4.15, 4.1, 1.75, "", MARK)
    d = box(c, 11.31, 4.15, 4.1, 1.75, "", COLOUR["between"], strong=True)
    for (x, *_), head, words in ((a, "I say", ("A tungsten wire can", "glow at 2500 °C.")), (b, "The test", ("A laboratory weighs it", "before and after the glow.")),
                                 (d, "I am wrong if", ("it gets lighter,", "or it breaks."))):
        c.text((x, 4.7), r"\strut \textbf{" + head + "}", pos="center")
        for k, t in enumerate(words):
            c.text((x, 4.18 - 0.45 * k), r"\strut " + t, pos="center", size="footnotesize")
    link(c, a, b)
    link(c, b, d)
    e = box(c, 9.0, 1.15, 4.1, 1.5, ["In air: it burns.", "Wrong. Keep the air out."], "#BE123C")
    f = box(c, 3.4, 1.15, 4.6, 1.5, ["In argon: it goes on", "glowing. Not wrong so far."], "#0D9488")
    link(c, b, f)
    link(c, b, e)
