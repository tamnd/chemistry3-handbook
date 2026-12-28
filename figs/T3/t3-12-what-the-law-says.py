"""T3, Chapter 12, fig:gwr-what-the-law-says. Four kinds of claim on the list of directive (EU) 2024/825, and a sentence that is not on it. Short words of ours, no legal advice."""

from _t3 import RIGHT, WRONG, cross, hook, page, says, words

from chb.figlib import FULL, figure


@figure("t3-12-what-the-law-says", size=(FULL, 3.2), kind="drawing",
        alt="A table with four rows. A general word, eco-friendly, is out without a proof; a number with a what and a line is "
            "not on the list. A seal of the seller is out; a scheme with certificates or a public office is not on the list. A part as the whole "
            "is out; the sentence the box is made of old paper is not on the list. Neutral by payment is out for a product; we pay for a "
            "forest is not on the list, if it does not mislead.")
def views(c):
    page(c, FULL, 3.2)
    words(c, 5.6, 7.75, "on the list", colour=WRONG)
    words(c, 10.7, 7.75, "not on the list", colour=RIGHT)
    for k, (name, out, may) in enumerate(((["a general", "word"], ["eco-friendly, and no", "proof behind it"], ["a number with a what", "and a line"]),
                                           (["a seal"], ["a leaf that the seller", "drew himself"], ["a scheme with a certificate,", "or a public office"]),
                                           (["a part as", "the whole"], ["made of old paper, when", "only the box is"], ["the box is made of", "old paper"]),
                                           (["neutral by", "payment"], ["a climate neutral product,", "because we pay"], ["we pay for a forest,", "if it does not mislead"]))):
        y = 6.65 - 1.6 * k
        c.segment((0.2, y + 0.8), (13.26, y + 0.8), color="light", width=0.8)
        words(c, 0.2, y, name, pos="right")
        cross(c, 3.1, y, 0.16)
        words(c, 3.5, y, out, pos="right")
        hook(c, 8.4, y, 0.2)
        words(c, 8.8, y, may, pos="right")
    says(c, 13.2, 0.4, "our short words for the law")
