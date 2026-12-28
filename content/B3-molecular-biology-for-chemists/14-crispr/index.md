---
title: CRISPR
---

In 1987 a group in Japan read a gene of a bacterium, letter by letter. Behind it they found something that they had not looked for. The same piece of text stood there five times, and between each two copies stood 32 other letters. They put it into their paper, and nobody could say what it was for. *What would you have asked next?*

::: figure fig:cpr-opening {fig=b3-14-opening-five-times-the-same width=1}
Five equal pieces in one line of text, and something different between each two. The line is broken into three rows. All letters are invented for this page.
:::

It took eighteen years until somebody knew what the letters *between* the copies were. They were pieces of the DNA of viruses. The bacterium carried a list of its old enemies, and it carried a protein that compares. In this chapter you follow the list from the first puzzled sentence to a protein that cuts DNA at a place that you can write down.

Many people have heard the name CRISPR, and most have heard the same sentence with it: "It rewrites genes." Look at the middle picture of @fig:cpr-three-views and try to find the pen. There is none. *The protein can cut, and that is all it can do.* Who writes, then?

::: figure fig:cpr-three-views {fig=b3-14-three-views-cas9 width=1}
A cut at one place in three views. For the eye one band in a gel becomes two. For the molecule a protein holds a guide of RNA against one strand and cuts both. On paper there is a number: at how many places would the guide fit by chance?
:::

This is a chapter about how the protein finds its place, how sure it can be, and what comes after the cut. It has no rule for the choice of a guide and no list of targets. It does not say how such a protein gets into a cell. The last section asks questions that chemistry cannot answer, and it gives you the answers of others with their names, not ours.

## Goals

After this chapter you can:

- tell the discovery as a chain of observations, and say which one made a memory hard to deny;
- say what the protein looks for first, and what opens the helix;
- compute how many places fit by chance, with no letter wrong, with one and with two;
- say what each way of mending leaves behind, and foretell the frame;
- tell a question of fact from a question of value.

## Are you ready?

1. One strand says 5′-CGAGT-3′. What does the other strand say, read from its own 5′ end?
2. A letter is damaged in one strand. How does the cell know which letter belongs there?
3. How many different texts of 20 letters are there?
4. A message loses one letter near its start. What happens to the words behind it?

The answers are these. In question 1 it says 5′-ACTCG-3′, for the strands run in opposite directions (@sec:dna-opposite). In question 2 the other strand tells it (@sec:dmg-cut-fill-close). Keep this answer in mind, for in this chapter *both* strands are cut. In question 3 there are $4^{20} = 1.1\times10^{12}$. In question 4 all of them are read in a wrong frame (@sec:cdn-one-two-three).

## Predict

A gene is cut through both strands. The cell mends the cut, and on the way some letters are lost or added, once this many and once that many. In which share of the cases is the frame of the text still right: about 10, 33, 50 or 90 percent?

Write down your guess and one reason. The answer is in @sec:cpr-frame, and it comes in two steps. The first step is a sum that you can do now. The second one is a measurement that corrects it.
