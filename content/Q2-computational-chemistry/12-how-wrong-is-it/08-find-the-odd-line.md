---
title: Find the odd line
---

**An activity on paper.** It takes about 40 minutes, for one person or for two. No person has tried it for us yet.

## The question

Twenty numbers stand in a table, and three of them are wrong. We changed them ourselves. Can you find them without a program and without looking anything up?

::: lab lab:err-find-the-odd-line (Twenty lines, three of them wrong) {kind=activity materials=none}

You need a pencil and squared paper. It is a list of numbers, and that is all you handle.

The sheet of @fig:err-lab-sheet has the Gibbs energies for the step of twenty molecules from the gas into $\ce{H2O}$, in kJ/mol at 298 K. A number below zero means that the molecule likes to be in the liquid. The lines are mixed, as in a real list that was joined from several papers.

**Before you start.** Write down your guess. How will a wrong line give itself away?

**The search.**

1. *Sort* the molecules by kind. The end of the name helps: -ane, -ene, -ol, -one.
2. In each kind, put them in order by the number of carbon atoms.
3. *Draw* one graph for each kind: across the number of carbon atoms, up the energy.
4. Look at the steps from one molecule to the next. How large are they?
5. Mark every line that you do not believe. Write a reason beside each mark. "It looks odd" is not enough.
6. For each marked line, write down what you would expect from its neighbours, with a range.
7. *Play detective.* What kind of slip can have made the wrong number? Three different ones are hidden here.

**Stop here and count.** Did you mark more than three lines? Then decide which three you are surest of. Did you mark fewer? Then leave it so.

**With a friend.** Take seventeen good lines from your sorted table and change three others in a new way. Give the list to your friend.

:::

::: figure fig:err-lab-sheet {fig=q2-12-lab-find-the-odd-line width=1}
The sheet. Seventeen of the twenty lines are measured values from the table of this chapter, and three lines were changed by us.
:::

## Compare

Do your own work first. These are our numbers.

The three wrong lines are heptane, butan-1-ol and oct-1-ene.

| Line | On the sheet | Expected from its neighbours | In the file | The slip |
| --- | ---: | ---: | ---: | --- |
| heptane | −11.2 | about +11.1 | +11.2 | a minus sign too much |
| butan-1-ol | −17.9 | −19.7 | −19.7 | two digits changed places |
| oct-1-ene | 1.9 | about 7.6 | 8.0 | the number is still in kcal/mol |

*Heptane* is the easy one. All alkanes stand above zero, and one far below it cannot belong to them.

*Oct-1-ene* is harder. A value of 1.9 is not impossible in itself. But its neighbours climb slowly, 5.5, 5.8, 6.6, and the next one should not fall. If you divide 8.0 by 4.184, you have the slip.

*Butan-1-ol* is the hard one. It is off by only 1.8 kJ/mol. You find it because the other alcohols go up in such even steps, about 0.6 for each carbon atom. In a graph of all twenty lines nobody would see it.

*Did you mark acetone?* Many alcohols and ketones are close to each other, and the sheet has no ketone with four carbon atoms, so the series of acetone has a gap after its first line. Acetone is right. A line may be a little odd and still be true.

*What the detective cannot do.* You found slips that break a pattern. A line whose error follows the pattern stays hidden. For such a line only the old paper helps (@sec:err-one-line).
