"""B3, Chapter 6, fig:trx-three-words. A table: copying DNA, transcription and translation beside each other."""

from _b3 import page, table
from chb.figlib import FULL, figure

ROWS = [["", "copying DNA", "transcription", "translation"],
        ["What is read?", "both strands of all DNA", "one strand of one gene", "the message"],
        ["What is made?", "DNA", "RNA", "a protein"],
        ["Which letters?", "the same four", "the same, U for T", "20 amino acids"],
        ["How often?", "once before a division", "again and again", "again and again"],
        ["Where is it told?", "Chapter 4", "here", "Chapters 8 and 9"]]


@figure("b3-06-three-uses-of-the-word-copy", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A table with three columns. Copying DNA reads both strands of all DNA and makes DNA, once before a division. Transcription reads one strand of one gene and makes RNA with U for T, again and again. Translation reads the message and makes a protein of 20 amino acids, again and again.")
def three_words(c):
    page(c, FULL, 1.5)
    table(c, 0.15, 3.65, [2.7, 3.7, 3.6, 3.3], ROWS, line=0.58, inks={})
