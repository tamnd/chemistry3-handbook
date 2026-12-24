---
title: Notes
---

## History

::: note {for=history}
The number $E - V + P$ is older than any computer and older than the ring of benzene in a line. In mathematics it is called the cyclomatic number or the circuit rank. An encyclopedia says that Gustav Kirchhoff brought it in [@wikipediacyclomaticnumber2026]. He is the Kirchhoff whose rules you use for electric circuits.

David Weininger published the way to write molecules that we read in this chapter in 1988 [@weininger1988]. The numbers that spread are older still. H. L. Morgan described a method at Chemical Abstracts Service in 1965 [@morgan1965], when the lists of structures were on punched cards and tapes. Of both papers we know only the titles. Our rounds are a short form for teaching, and we do not claim that they are the steps of the paper.
:::

## For teachers

::: note {for=teachers}
You need no computer. Each output is printed, and @lab:gph-paper-and-string makes the reader of @alg:gph-read out of two people, a coin and some paper. The lab is not yet tested by a person.

Watch for one thing: the learner sees the ring at once and does not understand why a program needs a proof. Read a table of neighbours aloud and ask for the number of rings before anybody may draw. After that the subtraction is an answer to a question.

For a short lesson take @sec:gph-telephone, @sec:gph-take-away and problems 1, 2 and 5. The proof of @thm:gph-ring-count needs no algebra but one subtraction, so it can be done with an eraser. For learners who already write programs, @exr:gph-charges and @exr:gph-ring-bonds are the real work.

We looked for studies on the two wrong ideas in this chapter, that a program sees the drawing and that each molecule has only one line. We found none, and we do not say how common they are.
:::

## Where the numbers come from

- *Lines and formulas.* They come from the records of substances of this handbook. For each line of the text a second program in another language counted the atoms, bonds, rings and hydrogens again and got the same numbers.
- *Outputs.* All outputs are from runs of the files in `examples/F5`.
- *The rules of the lines.* From the OpenSMILES specification [@opensmiles2016]. Our reader knows only a small part of it.
- *Computed for this chapter.* The times for all lists of partners, with a thousand million lists in each second. This speed is a round number that we chose.
- *Invented.* The two colleagues, the friend at the telephone, the wrong list in @exr:gph-five-bonds, and the two faults in the file with fifty lines.

## Where it goes

Chapter 12 asks real databases for such lines, and finds records in which somebody made a mistake. How do large collections deal with that? For one of them a paper describes programs that check each structure and bring it into a standard form before it goes in [@bento2020]. (We read the abstract.) Volume F9 opens the full reader: hands, charges, the smallest set of rings, the canonical line, and the search for a piece of a molecule in millions of others.

Behind the last section lies an open question of mathematics. Nobody knows whether there is a method for *all* graphs that is always fast [@wikipediagraphcanonization2026]. For molecules it is no trouble in daily work, because an atom has few neighbours and few of them are alike.

## Talk about it

1. A program says that two lines are different molecules. Another one says that they are the same. How do you find out who is right, without a third program?
2. Two companies have lists of their substances and want to know which ones they both have. They do not want to show each other the lists. What could they exchange?
3. A drawing says things that our two lists do not. Name three, and say for each whether you would miss it.
