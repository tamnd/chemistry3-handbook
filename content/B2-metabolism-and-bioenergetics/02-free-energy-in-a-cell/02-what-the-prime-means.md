---
title: What the Prime Means
---

## A small stroke with a long meaning {#sec:fre-prime}

Look at the sign once more: $\Delta G^{\circ\prime}$. The ring you know. It says that each dissolved substance stands at 1 mol/L and each gas at 1 bar. For a chemist who works with strong acids this is a fair choice. For a cell it is a strange one, because the ring also puts the *hydrogen ion* at 1 mol/L. That is a pH of 0, and no cell would live through it.

So the people who study cells have agreed on another starting line, and the prime is its sign.

::: definition def:fre-biochemical-standard-state (Biochemical standard state) {lean="none: a definition, with nothing to prove"}
In the **biochemical standard state** the pH is held at 7, or at another value that the table names. Water has the activity 1. All the other substances stand at 1 mol/L, and one name stands for all the charged forms of a substance together. A standard value at these conditions has a prime: $\Delta G^{\circ\prime}$ and $K'$.
:::

In this volume we call it "the standard value at pH 7". And we call the $\Delta G$ of @eq:fre-real-gibbs "the real value", and we add the cell to it. These words are longer than "delta G", and they save you from the most common mistake of the chapter.

*Why may water and the hydrogen ion stay out of $Q$?* Because in a cell they do not move. A litre of water has 55 mol of water, and a reaction that uses a thousandth of a mole changes nothing in this. The hydrogen ion is rare, but a cell has buffers which hold the pH. So both are put into the constant, once and for all. A substance whose amount stands still does not have to be counted again and again.

One name for all charged forms, this is a gift of the same kind. ATP in water of pH 7 is a crowd of particles, some with four negative charges and some with three, and many of them hold a magnesium ion. Nobody wants to write one equation for each of them. The prime allows us to write "ATP" and to mean the crowd.

## What the table holds fixed {#sec:fre-held-fixed}

A gift has a price. The value is right for the conditions of the table, and it changes when they change (@fig:fre-stands-still).

::: figure fig:fre-stands-still {fig=b2-02-what-stands-still width=1}
What a table holds fixed, and what you still have to bring yourself. The upper row belongs to the standard value. The lower row belongs to the cell.
:::

*The pH.* Suppose that a step gives off a hydrogen ion. The table does not show the ion, but it is there. If the pH goes up by 1, the ion gets ten times rarer, and the step gets easier by 5.71 kJ/mol at 25 °C. One of the steps of Chapter 5 is of this kind, and in the table it goes up by 6.30 kJ/mol. @fig:fre-ph-tips shows how the pH tips it over. For a step that takes or gives no hydrogen ion the line is flat.

::: figure fig:fre-ph-tips {fig=b2-02-ph-tips-it width=1}
The standard value of a step that gives off one hydrogen ion, against the pH, at 25 °C. At pH 7 it is the 6.30 kJ/mol of the table, and above pH 8.1 it is negative. Computed; that phosphate also changes its charges with the pH is left out.
:::

*Magnesium and salt.* A magnesium ion has two positive charges, and it likes to sit on the phosphate groups of ATP. It holds ATP more strongly than ADP, so it is a help for the side of ATP. The people who run a large free table of such values, eQuilibrator, say what this does. For ATP and water at pH 7 they give about −28 kJ/mol with the magnesium of a normal cell, and about −31 without any [@equilibratorfaq2026]. All other salts change the value a little too, because charged particles feel their neighbours. The table on your desk has *one* choice for all of this [@beber2022].

*The temperature.* Almost all tables are for 25 °C, and you are at 37 °C. For most steps this moves the standard value by a few kilojoules at most. But the factor $RT$ in front of the logarithm is known exactly, so we always use the $RT$ of 37 °C for a warm cell.

Now compare two books. One says −30.5 kJ/mol for ATP, another one says −28, and a third one −36. *Which one is wrong?* Perhaps none. They have held different things fixed. The free table had a −36 itself, in its first form without magnesium [@equilibratorfaq2026]. A standard value without its pH, its magnesium and its temperature is like a height without the words "above the sea". We take −30.5 kJ/mol in the whole volume, so that all the sums fit together.

## What the prime does not hold {#sec:fre-not-held}

Here is the line that matters most in @fig:fre-stands-still. The table holds pH, water, salt and warmth. It does *not* hold the concentrations of the cell. It puts 1 mol/L there, and in a cell nearly everything is hundreds or thousands of times thinner.

How much does this do? For a step with one substance on each side, 1 mol/L on both sides or 1 mmol/L on both sides give the same $Q$, and so nothing happens. For a step that turns one molecule into *two* it is another story. At 1 mol/L the quotient is 1. At 1 mmol/L it is $10^{-3} \times 10^{-3}/10^{-3} = 10^{-3}$, and this is worth three times 5.94, or 17.8 kJ/mol. A thin solution helps those who fall apart. In Chapter 5 a step with +23.9 kJ/mol in the table comes to rest almost exactly where the cell is, and this is the reason.

So one rule must be kept when you put numbers into $Q$. Use mol/L, and not mmol/L. If the number of substances is the same on both sides, the mistake cancels. If it is not, you are wrong by 17.8 kJ/mol, and no one will warn you.

::: check chk:fre-prime
@fig:fre-check-prime has four cards. Each one gives a condition that somebody has changed.

1. Which cards change the standard value at pH 7, as the table has it?
2. Which cards change the real value in the cell?
3. A step gives off a hydrogen ion and has +3 kJ/mol at pH 7 and 25 °C. How large is it at pH 8?
:::

::: figure fig:fre-check-prime {fig=b2-02-check-the-prime width=1}
For @chk:fre-prime. Four changes, one on each card.
:::
