---
title: Notes
---

## History

::: note {for=history}
The custom to let a first program print a greeting comes from Brian Kernighan. It stands in a tutorial of his from the 1970s, and in the well-known book on the language C of 1978 [@wikipediahelloworld2026]. We print water, because a chemist can check the number.

The pile has several fathers. Alan Turing wrote in 1946 of "bury" and "unbury". Klaus Samelson and Friedrich Bauer thought of their cellar in 1955 and asked for a patent in 1957. Charles Hamblin had the idea on his own in 1954 [@wikipediastackdatatype2026]. Go was made by Robert Griesemer, Rob Pike and Ken Thompson and has been public since November 2009 [@wikipediagolanguage2026]. Pike and Thompson had already found the way of writing characters as bytes that this chapter uses, in September 1992 [@wikipediautf82026]. We take all this from encyclopedia articles, and we did not open the first papers.
:::

## For teachers

::: note {for=teachers}
You need no computer for this chapter. Every output that you see was printed by the program in the folder `examples/F5`, and the pile can be played with saucers. A class that has computers should still play first. Whoever was once the program understands why it asks about places and not about hydroxides.

Roy Pea found one idea behind many mistakes of beginners: a hidden mind in the machine that knows what they mean [@pea1986]. We read only the abstract of his paper. @lab:hlo-be-the-parser is made against this idea. Watch the one who obeys. As soon as this person doubles the oxygen "because it is lime", stop and ask for the number of the rule. The lab is not yet tested by a person.

For a short lesson take @sec:hlo-pile and the lab, and leave the listings out. For learners who already write programs, the five sections go fast. For them the real work is in @exr:hlo-grammar, @exr:hlo-charges and @exr:hlo-not-whole.
:::

## Where the numbers come from

- *Masses.* The short values of the standard atomic weights [@ciaaw2026], from the table of elements of this handbook. The program keeps a copy of its own in `examples/F5/formula/masses.go`, and a test compares the two. For the elements without a standard atomic weight the program gives an error and no number.
- *Outputs.* All outputs of the program, its messages and the counts of characters and bytes come from runs of the files in `examples/F5`. The messages of the compiler in @sec:hlo-break-it are from Go 1.26.5 on Linux. Another version may use other words.
- *Go.* What the chapter says about the language is checked against its specification [@gospec2026], its first tutorial [@gostart2026] and an article on texts and bytes [@pike2013].
- *The count of good formulas* in @exr:hlo-four-characters is from a small program that tried all texts with one to four characters.
- *Invented.* The ten labels, the colleague's table in @exr:hlo-off-by-seventeen, the friend, the cat, and the four programs of @fig:hlo-check-message.

## Where it goes

Chapter 2 asks how you know that a program is right, and it takes the slip of one and the parser of this chapter as its first patients. Chapter 3 reads the files of instruments, with the same rules for messages. The pile comes back in Chapter 11, where a branch in a written structure opens a bracket of its own.

## Talk about it

1. A program mends small mistakes in silence, and it is right 99 times out of 100. Would you want it for a list of medicines? For a shopping list?
2. "The computer made a mistake." When is this sentence true, and who made the mistake in the other cases?
3. In the lab one of you had to forget that a hydroxide is a hydroxide. Where in daily life is it good that somebody only follows the rules, and where is it bad?
