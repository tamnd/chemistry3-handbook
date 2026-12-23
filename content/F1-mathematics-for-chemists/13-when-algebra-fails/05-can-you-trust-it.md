---
title: Can you trust it?
---

@fig:num-program-says shows a curve from a program, on the left. It is the substance B of the chain in @sec:num-chain. The curve is smooth. It starts at zero, rises, has one top and falls, as it should. Nothing is negative and nothing explodes. Would you print it?

::: figure fig:num-program-says {fig=f1-13-program-says width=1}
Left: the share of B, computed with backward steps of 4 minutes and drawn as a smooth line. Right: the same curve, a run with half the step, and the formula.
:::

It is wrong by a fifth. The top should be 0.296 and it is 0.241, and it comes two minutes late. You see it on the right, where the formula stands beside it. Without the formula nothing in the picture warns you. The line is so smooth because the drawing program has drawn it smooth.

A computed number can be wrong for three reasons. The step is too long, or the rule in the program is not the one that you meant, or that rule is not the one of the world. The number looks the same in all three cases. So you must ask it questions.

## Four tests {#sec:num-four-tests}

@fig:num-four-tests has four of them. No one of the four is enough, since each is blind to something that another one sees.

::: figure fig:num-four-tests {fig=f1-13-four-tests width=1}
Four tests for a computed number. Read the last column too.
:::

**The sum.** Something must stay the same: the number of atoms, the charge, the mass. For the chain it is A + B + C. In @fig:num-total-drifts somebody has forgotten one term, the part of B that goes on to C. Each single curve looks possible, but the sum climbs from 1 to 2.7. The test costs one more column in the table, so let it always stand there.

::: figure fig:num-total-drifts {fig=f1-13-total-drifts width=1}
The chain in steps of 2 minutes. On the right, what goes from B to C arrives in C and is not taken out of B.
:::

But remember the walk that exploded in @sec:num-still-rules. It said $-11{,}068$ for R and $+11{,}068$ for P, and its sum was 1.000. A sum tests the bookkeeping and nothing else.

**Half the step.** You know this one from @rem:num-two-runs. It also works where no formula is at hand. Take the chain again, but now B can only go on when *two* B meet. Then the rate is proportional to the square of B, and the trick of @sec:two-steps-in-a-row does not work any more. The steps do not care.

::: example ex:num-half-the-step (A chain whose formula you do not have)
A turns into B with 0.10 per minute. Two B meet and become C, and B loses $0.50\,\mathrm{B}^2$ per minute, when B is counted as a share. How much has become C after 20 minutes? Here are five runs with the method of Euler, and by how much each differs from the one before.

| Step | 4 min | 2 min | 1 min | 30 s | 15 s |
| --- | --- | --- | --- | --- | --- |
| Share of C | 0.7484 | 0.6993 | 0.6771 | 0.6667 | 0.6617 |
| Change | | $-0.0491$ | $-0.0222$ | $-0.0104$ | $-0.0050$ |

Each change is about half of the one before. So the changes that would still follow are 0.0025, 0.0012, 0.0006 and so on, and together they are 0.0050. The answer is $0.6617 - 0.0050 = 0.6567$. A run with 4000 steps of Heun gives 0.6567 too.
:::

@fig:num-half-the-step shows the runs coming together. Look at how they do it. The changes get smaller *by the factor that belongs to the method*: 2 for Euler, 4 for Heun. If yours do not, there is a fault in the program, even when the changes are small. There is also a limit at the other end. With millions of steps the rounding of the calculator adds up, and then a shorter step makes things worse. Chapter 12 has more about this.

::: figure fig:num-half-the-step {fig=f1-13-half-the-step width=1}
The chain in which two B must meet. Left: the runs come together when the step gets shorter. Right: the last value of each run above the length of its step.
:::

**A known case.** Switch something off until a formula fits. Start the chain of the example with B only. Then B must follow $1/(1 + 0.50\,t)$, by the formula of @sec:fas-second-order, and after 20 minutes 0.0909 should be left. The program with steps of 15 s says 0.0884, and with half the step it comes nearer. That is good. Now suppose that somebody has typed $0.50\,\mathrm{B}$ instead of $0.50\,\mathrm{B}^2$. The sum is still 1. Half the step gives a quiet row that comes to rest at 0.831. Only the known case cries out: 0.000 02 is left and not 0.09.

**A second way.** Do it by another method, with another program, or let another person do it who has not seen yours. For the pH of the juice we had halving and could take tangents. If both give 5.03, the fault is hardly in the root finding. A second way is the most work and the best test, because your own habits are not in it.

## Five papers and one minus sign {#sec:num-minus-sign}

From 2001 on, a well known laboratory published the shapes of several proteins that carry substances through the wall of a cell. The shapes were computed from X-ray pictures. One small program on the way had been written in the laboratory itself. It exchanged two columns, and so a small difference changed its sign all through the data. In 2006 the group withdrew five papers [@matthews2007].

How did it come out? Another group had measured a related protein, and the two shapes did not agree [@ward2007]. That was the fourth test, a second way, by other people. Then the first group went back and found the sign themselves.

Look at what had gone before. There was a warning in the numbers. A measure of how badly the model fits the data was extraordinarily high, and it was explained by disorder in the crystal [@matthews2007]. Another way of computing made this number look reasonable, "hence confidence was placed in these models" [@ward2007]. These were careful people, and there was no trick. When a test complains, it is tempting to find a reason why it does not count this time.

::: remark rem:num-small-programs (The small program in the middle)
Big programs are used by thousands of people, and many faults have been found by them. The ten lines that you wrote last night to turn one table into another have one user. Give them a known case too: a table of three lines for which you know the answer.
:::

## What did we forget to put on the scales? {#sec:num-potassium}

Now to the stain of @sec:num-the-curve. The computed pH of lemon juice without soda is 1.79, and measured values go from 2.0 to 2.6 [@fda2007]. Do the four tests help? The charges add up. Half the interval changes nothing. An acid with one proton comes out as in @ex:num-acetic. Tangents find the same root. All four are passed, and the number is still wrong.

So the arithmetic solves the equation, and the equation is not the lemon. We put citric acid and water on the scales, and nothing else. But a lemon is part of a tree, and juice from a plant holds potassium. The food tables of the United States give 103 mg of potassium in 100 g of raw lemon juice [@usdafdc2025]. If we take 100 g for 100 mL, this is
$$ \frac{\qty{0.103}{g}}{\qty{39.1}{g/mol} \times \qty{0.100}{L}} = \qty{0.026}{mol/L} $$
of $\ce{K+}$. That is more than the oxonium itself, which is 0.016 mol/L at pH 1.79. It sits on the plus side of the balance exactly like the sodium of the soda, and we have left it out.

::: example ex:num-potassium (The lemon with its potassium)
Write $[\ce{Na+}] + [\ce{K+}]$ in @eq:num-lemon, with 0.0263 mol/L of potassium and no soda. Test pH 2.14. There $h = 0.00724$. The weights, all times $10^{-9}$, are 380 for the whole acid and 57.5 for the form with one charge. The other two are 0.3 and less, so leave them out. The mean charge is $57.5/437.5 = 0.131$, and the minus side is $0.25 \times 0.131 = 0.0329$. The plus side is $0.0072 + 0.0263 = 0.0335$. They differ by two percent. The 0.3 has two charges, and if you count it in, the minus side is 0.0332.

Do the same test for pH 1.79 and see which side is now too heavy.
:::

@fig:num-what-was-missing shows how the number moves. With calcium and magnesium, 6 mg of each, it goes on to 2.23, and it lies among the measured ones.

::: figure fig:num-what-was-missing {fig=f1-13-what-was-missing width=1}
The computed pH of lemon juice with more and more of its plus charge on the scales. The points use the constants of @ex:num-lemon. The thin bars show where three other sets of constants from the same collection would put them. Data: [@iupac2026; @usdafdc2025; @fda2007].
:::

You could not have found this with a better program. It took somebody who asked what is in a lemon.

## How many digits? {#sec:num-how-many-digits}

The thin bars in the figure tell you something else. The constants of citric acid were measured several times, in water with different amounts of salt. For the juice with two moles of soda, three other sets of constants from the same collection give 4.73, 5.02 and 5.79 [@iupac2026]. We found 5.03. The set that gives 5.79 is marked as uncertain by the collection itself.

So what is the pH? The halving can give you ten digits: 5.033 686 221. Nature has not promised them. A pH of 5, perhaps a few tenths more or less, is what we know. The computing is by far the most exact part of the whole story, and that is why it must not set the number of digits.

How do you hand over such a number? Write beside it what somebody else would need to doubt it. For our glass this could be:

> Lemon juice with two moles of baking soda for each mole of citric acid: pH about 5.0.
> Balance of the charges, solved by halving to 0.001; tangents give the same.
> Acid 0.25 mol/L; constants at 20 °C in 0.1 mol/L of salt; other constants give 4.7 to 5.8.
> Left out: potassium (adds about 0.15), $\ce{CO2}$ that stays dissolved (makes it lower).

A number with these lines can be checked, repeated and improved. A number without them can only be believed.

::: check chk:can-you-trust-it
1. Which of the four tests finds each fault? (a) The step is three times too long. (b) What leaves A is added to B twice. (c) The rate constant 0.15 per minute was typed as 0.51.
2. Three runs with Euler give 2.480, 2.440 and 2.420, each with half the step of the one before. What is your best answer? What would you say if they gave 2.480, 2.440 and 2.401?
3. A program follows the reaction A + B → C. Name two sums that must stay the same.
4. You want to test a program for the pH of an acid with three protons. How do you make it into one for which you know the answer?
5. A friend says: "I took steps of a millionth of a second, so the result is exact." Name two things that may still be wrong.
:::

You now have a curve for the lemon, and you know what it leaves out. The rest cannot be computed. It needs six glasses, a lemon and a strip of paper that changes its colour.
