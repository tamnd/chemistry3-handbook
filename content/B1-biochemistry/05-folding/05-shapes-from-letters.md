---
title: Shapes from letters
---

If the letters decide the shape, then it should be possible to *compute* the shape from the letters. For fifty years this was one of the large open problems of science. In the last few years it has changed more than anything else in this chapter.

## Learning from what was measured {#sec:fld-predict}

One way would be to compute all forces between all atoms and let the chain fold in the computer. For small proteins that has been done. For large ones it takes too much time, and the balance is a difference of two large sums, so small errors count.

The way that worked is another one. Around 100,000 different proteins have had their structure measured, and the sequences of billions of proteins are known [@jumper2021]. A program can learn from both. One hint in the sequences is easy to understand. Compare the same protein in thousands of living things. Sometimes two places far apart in the chain change *together*: where one gets larger, the other gets smaller. Then the two probably touch in the folded protein.

In 2020 there was a contest in which programs had to foretell structures that had been measured but not yet shown to anybody. In half of the cases the backbone from the program *AlphaFold* was 0.96 Å or less from the measured one, in the mean over its residues. For the next best program this number was 2.8 Å [@jumper2021]. A carbon atom is about 3 Å across, so 1 Å is a good result. In 2024 David Baker, Demis Hassabis and John Jumper received the Nobel Prize in Chemistry for the design of proteins and for foretelling their structures [@wikipediaalphafold2026].

## Read the doubt first {#sec:fld-doubt}

A structure from such a program looks as sharp as a measured one. The picture always has every atom. So the most useful thing that the program gives is a second number: for each residue it says *how sure* it is, from 0 to 100. Read this number before you look at the shape. Here is a common way to read it [@guo2022]:

| Score of the residue | How to read it |
| -------------------- | -------------- |
| above 80 | the place is probably good |
| 70 to 80 | the path of the chain is probably right |
| 50 to 70 | take care |
| below 50 | do not read a shape here; the chain may well have none |

Table: How sure is the program? A rough guide for one residue.

The last row holds a surprise. A low score can mean that the program failed. But often it means that this part of the chain has *no* fixed shape. In our cells about a third of all residues are in such loose parts [@wikipediaidp2026]. They are no mistakes. Many of them bind to one partner today and to another one later.

You can see the same thing in a measured structure. Look at @fig:fld-confidence. In the crystal of ubiquitin each atom has a number that says how much it is smeared out. Most of the chain is firm. The last five residues have numbers four times as high: they hang out into the water.

::: figure fig:fld-confidence {fig=b1-05-confidence-colours width=0.97}
The chain of ubiquitin, coloured by how far each residue is smeared out in the crystal (file 1UBQ). Beside it is the key for the score of a program. Note that the two run in opposite directions.
:::

## What it does not tell you {#sec:fld-not-told}

A shape is one answer, and this chapter had more questions. Compare them with what the program gives.

- *How firm is it?* The program gives a shape and no $\Delta G$. A change of one letter that opens the protein at body temperature can still give the same picture.
- *How does it get there?* The way down the funnel does not appear.
- *How does it move?* Many proteins have two shapes and work by going from one to the other. In Chapter 6 you will meet one. The program often shows only one of the two.
- *Is it right?* The score says how sure the program is. Whether it is right, only an experiment says.

So the measuring goes on. It has a better start now, because a foretold shape tells you where to look.

::: check chk:shapes-from-letters
1. Where does the knowledge in such a program come from?
2. A foretold structure has the score 92 in its middle and 35 in a loop of thirty residues. What do you say about the loop?
3. Name two things about a protein that a correct shape does not tell you.
:::
