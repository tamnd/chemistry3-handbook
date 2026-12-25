---
title: Count the Harvest
---

## Seven cuts for eight pieces {#sec:ket-seven-cuts}

What did you write down for the chain of 16 carbon atoms? If it was 8, you are in good company, and it is one too many. *The last cut makes two pieces at once.* A bar of chocolate with eight rows breaks into eight rows with seven breaks. So palmitic acid needs 7 rounds and gives 8 acetyl groups.

::: figure fig:ket-harvest {fig=b2-08-harvest-of-palmitate width=1}
The harvest of one palmitic acid. Seven cuts fill seven square and seven round trays. Eight acetyl groups go into the cycle of Chapter 7.
:::

Now the trays become ATP. How this happens is the story of Chapters 10 and 11. Until then we take the two measured numbers on credit: *a round tray, NADH, is worth 2.5 ATP, and a square one, $\ce{FADH2}$, is worth 1.5* [@wikipediabetaoxidation2026].

With them one round gives $2.5 + 1.5 = 4$ ATP. One acetyl group gives three round trays, one square one and one GTP in the cycle. That is $7.5 + 1.5 + 1 = 10$ ATP.

::: example ex:ket-palmitate (The whole bill of one chain)
How many ATP does a cell get from one palmitic acid?

*The rounds:* $7 \times 4 = 28$.

*The acetyl groups:* $8 \times 10 = 80$.

*The handle at the start:* −2.

*Together:* $80 + 28 - 2 = 106$ ATP.

*Do the electrons agree?* The rounds fill 14 trays with two electrons each, and that is 28. The eight acetyl groups have 8 electrons each, and that is 64. Together there are 92, as many as we counted in @sec:ket-electrons.
:::

Do it once with letters. A chain with an even number $n$ of carbon atoms has $n/2$ acetyl groups and $n/2 - 1$ rounds.

$$ \mathrm{ATP} = 10 \times \frac{n}{2} + 4 \times \left(\frac{n}{2} - 1\right) - 2 = 7n - 6 $$ {#eq:ket-atp-of-a-chain}

Each pair of $\ce{CH2}$ more brings 14 ATP more. It is a straight line (@fig:ket-atp-length).

::: figure fig:ket-atp-length {fig=b2-08-atp-against-length width=1}
ATP for one molecule against the length of the chain. Computed with @eq:ket-atp-of-a-chain for even chains from 4 to 24.
:::

Take none of these numbers for exact. The two values of the trays come from measurements, and older books use 3 and 2. With those, palmitic acid has 129. And a real mitochondrion leaks a little.

## For each gram, and for each breath {#sec:ket-per-gram}

::: example ex:ket-per-gram (Which fuel is the better one?)
Compare palmitic acid with glucose, first for a gram and then for a molecule of $\ce{O2}$. Glucose gives 30 to 32 ATP.

*For a gram:* a mole of palmitic acid weighs 256.4 g, so a gram gives $106/256.4 = 0.413$ mol ATP. For glucose it is $30/180.2 = 0.167$ to $32/180.2 = 0.178$ mol. Fat gives 2.3 to 2.5 times as much.

*For an $\ce{O2}$:* palmitic acid needs 23, and $106/23 = 4.6$. Glucose needs 6, and $30/6 = 5.0$ to $32/6 = 5.3$. Here *sugar* is ahead, by 8 to 16 percent.

*What this means:* there is no better fuel as such. If you must carry the store, take fat. If oxygen is what you lack, take sugar.
:::

Why is sugar ahead here? Part of the reason is the square tray. In glucose 2 of 12 trays are square ones, and in palmitic acid 15 of 46 are.

::: example ex:ket-rq (What does the breath say?)
How much $\ce{CO2}$ comes out for each $\ce{O2}$ that goes in, when palmitic acid burns?

From $\ce{C16H32O2 + 23 O2 -> 16 CO2 + 16 H2O}$ one gets $16/23 = 0.70$.

For sugar it is 6/6 = 1.00. You know the two numbers from @eq:nut-rq. *Now you can see where the 0.70 comes from.* A $\ce{CH2}$ needs oxygen for its carbon atom and for its two H, and the H do not come out as a gas.
:::

## Bent chains and odd chains {#sec:ket-odd-and-bent}

Oils are liquid because many of their chains have a C=C and a bend. Is this in the way?

Take oleic acid. It has 18 carbon atoms, and its double bond stands between C9 and C10. It is *cis*, so the chain has a bend.

::: figure fig:ket-bent-chain {fig=b2-08-bent-chain interactive=problem-mixed-chain width=1}
Oleic acid on its handle. Three rounds go as usual. Then the double bond stands at the wrong place, and one enzyme moves it. On a screen you can put the double bond at another place.
:::

Three rounds take six carbon atoms off. The double bond that began at C9 begins at C3 now. Act 1 wants to make one between C2 and C3, and there is no room for it. An enzyme helps, and it does only one thing: it moves the double bond to C2 and makes it *trans*. This is just the molecule that act 1 would have made. *So act 1 is left out, and with it one square tray.*

The bill for a straight chain of 18 is $7 \times 18 - 6 = 120$. Oleic acid gives $120 - 1.5 = 118.5$ ATP. The cell has lost nothing here. The two electrons were never in the molecule, because a C=C has two H less.

What if the double bond begins at an *even* carbon atom? Then it ends up at C4, beside the new one that act 1 makes at C2. Now a second enzyme is needed, and it spends two electrons of NADPH. That costs about 2.5 ATP and not 1.5 [@wikipediabetaoxidation2026].

And odd chains? They are rare in us. In the fat and the milk of cattle and sheep there are more of them [@wikipediabetaoxidation2026]. They go as usual until *three* carbon atoms are left. This last piece, propionyl coenzyme A, has nothing to cut. It takes up a $\ce{CO2}$, which costs one ATP, and becomes succinyl coenzyme A. You know this one: it is a station of the citric acid cycle. Keep it in mind for @sec:ket-count-carbon.

::: check chk:ket-harvest
@fig:ket-check-harvest is a bill for a chain of 14 carbon atoms. Somebody wrote it in a hurry.

1. Which line is wrong, and why is this so easy to get wrong?
2. What is the right sum?
3. Test your sum with the electrons. The molecule needs 20 molecules of $\ce{O2}$.
:::

::: figure fig:ket-check-harvest {fig=b2-08-check-harvest width=1}
For @chk:ket-harvest. A bill with one mistake.
:::
