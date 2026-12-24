---
title: Choose a basis
---

Somebody gives you a gas as a list of percentages and asks for its mass. The mass of how much gas? Nobody has said so. You may think that a number is missing. In truth you are free: you may choose it yourself.

::: definition def:ucf-basis (Basis) {lean="none: a definition of a choice, with nothing to prove"}
The **basis of a calculation** is the amount, or the time, for which you do the whole sum. You choose it before the first line, you write it at the top of the page, and every number below belongs to it.
:::

"For 1000 kg of juice" was the basis of the syrup in Chapter 1. "For 100 mol of air" was the basis of the table in @ex:ucf-air. The shares at the end do not depend on it. If you take 200 mol, each row doubles, the sum doubles, and all shares stay as they are.

## Which basis is the best? {#sec:ucf-good-basis}

The best basis is the one that makes the first line easy. Look at what you know.

- *Shares by moles are known:* take 100 mol. Each percentage turns into moles, and you have not calculated anything yet.
- *Shares by mass are known:* take 100 kg or 1000 kg.
- *A flow is known, and a flow is asked:* take one hour, or one day.
- *Something goes straight through:* take that. The next part of this section shows why.

::: figure fig:ucf-basis-changes-the-sum {fig=t1-02-basis-changes-the-sum width=1}
One task with four bases. All four give the same answer. The first one is short, and the others begin with work that nobody asked for.
:::

@fig:ucf-basis-changes-the-sum has one task and four bases. The answer is the same each time. What changes is the length of the way.

::: example ex:ucf-loop-gas (The gas for an ammonia plant)
*The question.* A gas for an ammonia plant has 24.75 percent of nitrogen, 74.25 of hydrogen and 1.00 of argon, by moles. What does one mole of it weigh? The composition is our round number, and Chapter 5 uses it again.

*The basis:* 100 mol of gas, because the shares are by moles.

| Gas | Amount, mol | Molar mass, g/mol | Mass, g |
| --- | ---: | ---: | ---: |
| \ce{N2} | 24.75 | 28.014 | 693.3 |
| \ce{H2} | 74.25 | 2.016 | 149.7 |
| \ce{Ar} | 1.00 | 39.95 | 40.0 |
| *sum* | 100.00 | | 883.0 |

*The answer.* 100 mol weigh 0.883 kg, so one mole weighs 8.83 g.

*Look back.* Three quarters of the molecules are hydrogen, and they carry only 17 percent of the mass. The argon is one molecule in a hundred, and it has 4.5 percent of the mass. In Chapter 5 this small guest makes a lot of trouble.
:::

## One factor for all rows {#sec:ucf-scale}

You worked with 100 mol. The plant does not. It takes, say, 1000 kg of this gas in each hour. Do you have to start again?

No. You have the answer for 0.883 kg. The plant has 1000 kg. So everything is larger by the factor
$$ \frac{\qty{1000}{kg}}{\qty{0.883}{kg}} = \qty{1132.5}{} , $$
and it is the same factor for *each* row and for each column. The nitrogen is $24.75 \times 1132.5 = 28{,}000$ mol in an hour, the hydrogen is 84,100 mol, the argon 1130 mol. The shares have not moved.

::: figure fig:ucf-scale-up-and-down {fig=t1-02-scale-up-and-down width=1}
From the small sum to the real flow. One factor for every number. A percentage and a molar mass do not get the factor, because they do not say how much there is.
:::

Which numbers get the factor? All that say *how much*: kilograms, moles, litres, and the flows of them. Which do not? Shares, densities, molar masses, temperatures. A larger pot of soup is not saltier, and it is not hotter (@fig:ucf-scale-up-and-down).

There is one way to spoil it. Do not begin with 100 mol for one stream and with 100 mol for a second stream of the same plant. The two streams are not equal in size, and only one of them can be your basis. The size of the other one follows, or somebody has to tell you.

## What goes straight through {#sec:ucf-what-stays}

Here is the fourth basis, and it is the clever one. In many plants one substance goes in by one way and comes out by one way, and nothing happens to it. The dry part of bread does this in an oven that dries it. If you hold on to this substance, it ties the two streams together.

::: example ex:ucf-rusk (Bread becomes rusk)
*The question.* 100 kg of bread with 38 percent of water are dried slowly until they have 5 percent of water. That is rusk. How much rusk is there?

*The basis:* the 62 kg of dry bread. They go in, and they come out.

*In the rusk.* Now the dry bread is 95 percent of the whole. So the rusk weighs
$$ \frac{\qty{62.0}{kg}}{\qty{0.95}{}} = \qty{65.3}{kg} . $$

*Look back.* The percentage of water fell by 33, from 38 to 5. Many people take 33 kg away and say "67 kg". That is wrong, because the 5 percent belong to another whole. The loaves lost 34.7 kg.
:::

::: figure fig:ucf-substance-that-stays {fig=t1-02-substance-that-stays width=1}
The dry bread goes straight through. It is 62 percent of what goes in and 95 percent of what comes out, and it is 62 kg both times.
:::

In dry air that takes up water, the dry air is such a substance. In a flame it is the nitrogen. In the ammonia plant it is the argon. When you meet a new drawing, look for the one that nothing happens to. You did it once already, in Chapter 1: it was the sugar in the syrup.

You now have all that an arrow needs. It has a flow, with a time in it. It has a composition, with a whole. And it has a basis at the top of the page.

::: check chk:ucf-basis
1. A list of ores gives percentages by mass. Which basis do you choose?
2. You worked with 100 mol, and the plant takes 5000 mol each hour. A share is 12 percent, a mass is 1.2 kg. What are they for the plant?
3. Milk has 13 percent of dry substance, and milk powder has 96 percent. How much powder can you get from 1000 kg of milk?
4. A friend chooses 100 kg of the juice *and* 100 kg of the syrup as a basis. What do you say?
:::
