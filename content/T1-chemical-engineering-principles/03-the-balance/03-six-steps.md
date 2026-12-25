---
title: Six steps
---

You have a task with two streams and five numbers. What do you do first? Most people look for a formula and put the numbers into it. For a small task this can work. For a plant it ends in a page full of numbers that belong to nothing.

Here is a better way. It has six steps, and they are always the same. The first sum comes in the *last* step.

::: figure fig:mbl-six-steps {fig=t1-03-six-steps width=1 interactive=mbl-six-steps-on-the-syrup}
The six steps on a card. Copy it onto a slip of paper and keep it beside you for this chapter. In the moving version the card is filled with one task, step by step.
:::

## The card {#sec:mbl-the-card}

1. **Draw.** One box for each unit, one arrow for each stream. Give each arrow a number and a name.
2. **Choose a line.** Draw it dotted and closed. Only the arrows that it cuts are in the account.
3. **Choose a basis.** An amount or a time, at the top of the page.
4. **Write down what you know.** Put each number at its arrow, and give a letter to each number that is missing.
5. **Count.** Are there as many equations as letters? The next section is about this step.
6. **Solve and check.** Begin with the tie. Then test the answer with a balance that you have *not* used.

@fig:mbl-six-steps has a small picture for each step. Why is the drawing first? A text gives its numbers in the order in which it was written, and this is rarely the order that you need. A drawing puts each number at its place. When a number has no place in your drawing, either the drawing lacks an arrow or nobody needs the number.

## The syrup, step by step {#sec:mbl-syrup}

Now the question from *Predict*. 1000 kg of juice have 15 percent of sugar, and they are boiled down to 65 percent. A large mill does this in a closed vessel that is called an evaporator.

::: example ex:mbl-syrup (From juice to syrup)
*1. Draw.* One box, the evaporator. Stream 1 is juice, stream 2 is syrup, stream 3 is steam.

*2. The line* goes round the box and cuts all three arrows.

*3. The basis:* 1000 kg of juice.

*4. Known:* the juice is 1000 kg with 15.0 percent of sugar. The syrup has 65.0 percent. The steam is pure water. *Missing:* the mass $m_2$ of the syrup and the mass $m_3$ of the steam.

*5. Count.* There are two letters. There are two substances, sugar and water, so you can write two balances. It fits.

*6. Solve.* Sugar is the tie, because it leaves by one arrow only: 150 kg come in, and 150 kg are in the syrup. That is 65.0 percent of it, so
$$ m_2 = \frac{\qty{150}{kg}}{\qty{0.65}{}} = \qty{230.8}{kg} . $$
The whole mass gives the steam:
$$ m_3 = \qty{1000}{kg} - \qty{230.8}{kg} = \qty{769.2}{kg} . $$

*Check* with the water, which we have not used. In: 85 percent of 1000 kg, which is 850 kg. Out: 35 percent of 230.8 kg, which is 80.8 kg, and 769.2 kg of steam. Together this is 850.0 kg. It agrees.
:::

::: figure fig:mbl-syrup-sheet {fig=t1-03-syrup-sheet width=1}
The evaporator with its line and its table of streams. Each row closes: what stands under stream 1 is the sum of what stands under streams 2 and 3.
:::

About 230 kg of syrup are left. Did you guess 500? Then you are with most people. The percentage goes up by a factor of about four, so the mass must go down by the same factor, because the sugar is the same. @fig:mbl-syrup-in-widths shows it without a number.

::: figure fig:mbl-syrup-in-widths {fig=t1-03-syrup-in-widths width=1}
The same account as bands. The sugar band is equally wide on both sides. Nearly all of the wide water band turns upwards and leaves.
:::

## Slow at first, steep at the end {#sec:mbl-steep-end}

You take 100 kg of water out of the 1000 kg of juice. How much stronger does it get? A sixth is easy to work out: 150 kg in 900 kg is 16.7 percent. That is hardly more than 15. You take the next 100 kg out: 18.8 percent. It goes slowly.

::: figure fig:mbl-strength-against-water-lost {fig=t1-03-strength-against-water-lost width=1 interactive=mbl-evaporate-slider}
The share of sugar against the water that has left, for 1000 kg of juice with 15 percent. In the moving version you take water out and watch the bar of the syrup.
:::

But look at the right side of @fig:mbl-strength-against-water-lost. From 700 to 769 kg, the last 69 kg of water, the share jumps from 50 to 65 percent. Why does the same kilogram of water do so little at first and so much at the end? Because the share is sugar divided by *all*, and at the end "all" is small. The formula says it in one line. If $m_3$ is the water that has left,
$$ w_2 = \frac{\qty{150}{kg}}{\qty{1000}{kg} - m_3} . $$ {#eq:mbl-strength}

The end of a boil-down is the part that needs a careful hand. A few kilograms of water too many, and the syrup is too thick for the pump.

## The balance that you have not used {#sec:mbl-unused-balance}

The check is not a decoration. Look at this task, in which the check does real work.

::: example ex:mbl-sea (Fresh water from the sea)
*The question.* A plant parts 1000 kg of sea water with 35 g of salt in each kilogram. It makes fresh water with 0.5 g/kg, and a brine with 65 g/kg. How much fresh water is it? The 35 g/kg are the mean of the oceans [@wikipediaseawater2026]. The other numbers are ours.

*Draw, line, basis.* One box, one arrow in, two arrows out. The basis is 1000 kg of sea water.

*Missing:* the fresh water $m_2$ and the brine $m_3$. Two letters, two substances.

*Solve.* No substance leaves by one arrow only, so there is no tie. We need both equations. The whole mass and the salt, in grams:
$$ m_2 + m_3 = 1000 , \qquad \qty{0.5}{}\,m_2 + 65\,m_3 = \qty{35000}{} . $$
The first one gives $m_3 = 1000 - m_2$. Put into the second one, this is $65{,}000 - 64.5\,m_2 = 35{,}000$. So
$$ m_2 = \frac{\qty{30000}{g}}{\qty{64.5}{g/kg}} = \qty{465.1}{kg} , $$
and the brine is 534.9 kg.

*Check* with the water. In: $1000 - 35 = 965$ kg. In the fresh water: 464.9 kg. In the brine: $534.9 \times 0.935 = 500.1$ kg. Together 965.0 kg. It agrees.

*Look back.* 0.23 kg of salt leave with the fresh water and 34.77 kg with the brine. More than half of the sea water goes back.
:::

::: figure fig:mbl-check-with-the-other-substance {fig=t1-03-check-with-the-other-substance width=1}
The table of the sea water. The rows for the salt and for the sum were used to find the answer. The row for the water was not used, and so it can test it.
:::

Why does the *unused* balance matter so much? Suppose that you had written "in: 1000, out: 465.1 and 534.9" as your check. The sum is 1000, and it looks good. But you *made* 534.9 by taking 465.1 away from 1000. This check would agree for each number, also for a wrong one. A check that can never fail is not a check. In @fig:mbl-check-with-the-other-substance the row that tests is marked.

::: figure fig:mbl-check-first-sum {fig=t1-03-check-first-sum width=1}
Check question. Three boxes. Which substance do you balance first in each of them, and in which box is there no tie?
:::

::: check chk:mbl-six-steps
1. Answer the question of @fig:mbl-check-first-sum.
2. From 1000 kg of the same juice 500 kg of water are taken out. What percent of sugar does it have then? Guess first, and then use @eq:mbl-strength.
3. A friend solves a task, finds 40 kg and 60 kg, and writes "check: 40 + 60 = 100". What do you ask?
4. Which step of the six is left out most often, do you think? Which one did *you* leave out the last time?
:::
