---
title: One pulls the other
---

The first thing that happens to a glucose in your cells is that it gets a phosphate group. That is useful. The sugar now has two minus charges, and it cannot slip out through the membrane again (@sec:lip-ions). But there is a problem. People say that this reaction "does not want to go". Molecules want nothing, so let us say it properly: its balance lies far on the side of glucose.

## The prime at the G {#sec:nrg-prime}

Biochemists write a small stroke at the sign of the standard Gibbs energy, $\Delta G^{\circ\prime}$, and say "delta G prime". You will find it in each table of this subject, and it changes the meaning of four things.

::: remark rem:nrg-prime (What the prime changes)
- The pH is 7. In the standard of the physical chemist H⁺ has 1 mol/L, which is pH 0, and no protein of a cell would live there.
- Water has the activity 1 and is left out of $Q$, and so is H⁺.
- A name such as "phosphate" or "ATP" means all its charged forms together. At pH 7 phosphate is a mixture of $\ce{H2PO4^{-}}$ and $\ce{HPO4^{2-}}$, and nobody wants to write this down each time.
- All other dissolved substances have 1 mol/L, as before.

Everything that you have learned about $\Delta G^\circ$, $K$ and $Q$ stays as it was.
:::

The law itself is the one of @eq:far-gibbs-quotient, with the prime:

$$ \Delta G = \Delta G^{\circ\prime} + RT\ln Q. $$ {#eq:nrg-real-gibbs}

Read it from left to right. $\Delta G$ is what counts here and now, with the concentrations that are in the cell. $\Delta G^{\circ\prime}$ is a number from a table. It tells where the balance is, and nothing else. $RT\ln Q$ says how far the cell is away from the standard, in which each substance has 1 mol/L.

For our sugar the table has

$$ \text{glucose} + \text{phosphate} \to \text{glucose 6-phosphate} + \ce{H2O} \qquad \Delta G^{\circ\prime} = \qty{+13.8}{kJ/mol}. $$ {#eq:nrg-sugar}

What does this mean for a cell with 10 mmol/L of phosphate? The constant is $\mathrm{e}^{-13.8/2.479} = 0.0038$. So at the balance there would be $0.0038 \times 0.010 = 0.000038$ glucose phosphate for each glucose, that is one for 26,000. A cell cannot live on this.

## Give it a partner {#sec:nrg-partner}

::: remark rem:nrg-recall-coupled (From thermodynamics: two reactions that share)
When a product of one reaction is a substrate of the other one, the two can run as one. Their $\Delta G$ add, and their constants multiply (@def:cou-coupled, @eq:cou-multiply). A reaction that goes uphill can run if its partner goes downhill by more. The two *must* share something. Without a shared piece the sum is only ink on paper.
:::

The partner is ATP. You know it from Chapter 12: a base, a sugar and three phosphate groups in a row. Water can take off the last group, and then ADP is left, with two.

$$ \text{ATP} + \ce{H2O} \to \text{ADP} + \text{phosphate} \qquad \Delta G^{\circ\prime} = \qty{-30.5}{kJ/mol} $$ {#eq:nrg-atp}

::: example ex:nrg-first-step (The first step of sugar)
Add @eq:nrg-sugar and @eq:nrg-atp. How large is the constant of the sum at 25 °C?

*Solution.* Phosphate and water stand on both sides and go out:
$$ \text{glucose} + \text{ATP} \to \text{glucose 6-phosphate} + \text{ADP}, \qquad \Delta G^{\circ\prime} = \qty{13.8}{} - \qty{30.5}{} = \qty{-16.7}{kJ/mol}. $$
The constant of the sum is e to the power of $16.7/RT$:
$$ \mathrm{e}^{\qty{16.7}{}/\qty{2.479}{}} = 840 $$

*Check.* The constants must multiply: $0.0038 \times 2.2 \times 10^5 = 840$.
:::

::: figure fig:nrg-hill {fig=b1-14-hill-with-a-partner width=0.95}
Two reactions apart, and the same two as one. The sugar step goes up, the step of ATP goes down by more, and together it is a way down. Standard values at pH 7 and 25 °C.
:::

Volume P3 has the same step with +12 and −31, from another table, and it finds 2100 (@ex:cou-glucose). Which number is right? Both tables come from careful work, and their sums differ by 2.3 kJ/mol. At 25 °C this is a factor of 2.5 in the constant. So nobody should print such a constant with three digits. For the question whether the sugar gets its phosphate, 840 and 2100 say the same thing.

::: figure fig:nrg-joined {fig=b1-14-joined-constant width=0.9}
The books of a joined reaction. Energies are added, and constants are multiplied.
:::

## A shared piece, or nothing {#sec:nrg-shared}

Now look at the condition again, because it is the place where most people slip. Picture a cup with glucose and phosphate. In the same cup somebody splits ATP with water, much of it, and heat comes out. Will the sugar get its phosphate now?

It will not (@fig:nrg-not-by-heat). The heat makes the cup a little warmer, and that is all. The balance of the sugar does not see where the heat came from. In a cell this way is closed twice, because all of the cell has one temperature, and heat can do work only when it runs from hot to cold.

::: figure fig:nrg-not-by-heat {fig=b1-14-not-by-heat width=1}
Left, two reactions side by side. ATP gives its phosphate to water, and the sugar gets nothing. Right, the enzyme holds both, and the group goes from one to the other. Only the right side is a joined reaction.
:::

What the two have to share is the phosphate *group*. The enzyme has a pocket for glucose with a place for ATP beside it. The last phosphate of ATP goes straight over to the oxygen atom on carbon 6 of the sugar. It is never free. This is also why the enzyme closes its two halves around the sugar (@sec:enz-glove): with the pocket open, water would come in and take the group, and one ATP would be lost for nothing.

So the sentence "the energy of ATP drives the reaction" is short and a little dangerous. It sounds as if something were flowing from one to the other, like a current. What goes over is a group of atoms. The energy is in the books.

Chapter 10 left you with a similar question. How does a cell join two sugars, when water is everywhere and the balance lies on the side of the single ones? In the same way: first a phosphate goes onto the sugar, paid for by ATP or by one of its relatives, and later it is part of the better leaving group (@sec:link-two-of-them). And the chain of a protein, which water takes apart downhill, costs about 4 ATP for each residue [@bionumberspower2026].

## Pulled from in front {#sec:nrg-from-front}

Not each uphill step has an ATP beside it. Look at the ten steps from glucose to pyruvate in @fig:nrg-ten-steps. For each one there are two bars: the number from the table, and the real one in a red blood cell, computed from measured concentrations [@wikipediaglycolysis2026].

::: figure fig:nrg-ten-steps {fig=b1-14-ten-steps-twice width=1}
The ten steps from glucose to pyruvate. Pale bars: the standard value. Dark bars: the value in a red blood cell, from measured concentrations. The two kinds of bars are not the same thing, and only the dark ones say which way a step goes.
:::

Four dark bars stand a little above zero: steps 5, 7, 8 and 9. Do these steps run backwards? No. When sugar runs down the whole line, each step in it must lie below zero, even if only by a little. The highest of the four has $+2.4$ kJ/mol, which is a factor of 2.5 in $Q$. A mistake in the measured concentrations can make as much. So read these bars as "close to balance, and we cannot say more".

Step 4 cuts the six carbon atoms into two threes. In the table it has $+23.9$ kJ/mol. That is a higher hill than the one of our sugar, and no ATP takes part. By the table this step should hardly go at all. In the cell it stands at $-0.2$ kJ/mol, and it runs. How can that be?

::: example ex:nrg-from-front (A hill of 23.9 that runs)
How small must $Q$ be, so that step 4 has $\Delta G = \qty{-0.23}{kJ/mol}$ at 37 °C? And how much of the two pieces is there, if the substrate stands at 0.1 mmol/L?

*Solution.* The number of the table is for 25 °C. We use it at 37 °C as an approximation, here and in the rest of the chapter. From @eq:nrg-real-gibbs with $RT = \qty{2.579}{kJ/mol}$:
$$ \ln Q = \frac{-\qty{0.23}{} - \qty{23.9}{}}{\qty{2.579}{}} = -\qty{9.36}{}, \qquad Q = \qty{8.6}{} \times 10^{-5}\ \text{mol/L}. $$
One molecule becomes two, so $Q$ is the product of two concentrations divided by one. If both pieces have the same concentration $c$, then $c^2 = 8.6 \times 10^{-5} \times 1.0 \times 10^{-4}$, and $c = 9.3 \times 10^{-5}$ mol/L.

*Check.* So substrate and pieces all stand at about 0.1 mmol/L. That is no strange or extreme mixture at all.
:::

Two things work together here. The first is a matter of the ruler. For a reaction in which one becomes two, the balance moves towards the two when everything is thin. The standard of 1 mol/L is ten thousand times more than the cell has, so the number +23.9 is true and tells you little. The second is the traffic. The next enzymes take the pieces away, and so $Q$ stays below $K$. The step is not pushed from behind. It is *pulled from in front*.

You know this from Chapter 7, where it was one sentence: the product is taken away by the next enzyme before it can go back. Now you can say how far this reaches. Each factor of ten by which the products are kept low is worth 5.9 kJ/mol at 37 °C.

Look at the dark bars once more. Seven of them are close to zero. These steps run in both directions all the time, with a small difference. Only three steps, 1, 3 and 10, go far down. These three are like the falls in a river. The water behind a fall does not know what happens below it. Remember the three. In @sec:nrg-which-step the cell puts its brakes there.

::: check chk:one-pulls-the-other
1. @fig:nrg-check-join has three steps with their standard values. Which of them can go with one ATP under standard conditions, and what is the sum?
2. "One makes heat, and the other takes it up." Why is this no joined reaction?
3. In step 7 the table has −18.9 kJ/mol, and in the cell it is about zero. What does this say about $Q$?
4. A step has $\Delta G^{\circ\prime} = \qty{+11.8}{kJ/mol}$ and one product for one substrate. How low must the product be kept against the substrate, so that the step runs at 37 °C?
:::

::: figure fig:nrg-check-join {fig=b1-14-check-join width=0.9}
For check question 1. Three steps that go up, and the step of ATP. Standard values, invented for this page.
:::
