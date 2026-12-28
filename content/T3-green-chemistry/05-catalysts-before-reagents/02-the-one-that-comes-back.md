---
title: The One That Comes Back
---

A bus carries fifty people to work and is empty again. Nobody says that the people of one morning have used up a bus. But a bus does not run for ever. What is the right question to ask about it? Not "how many buses for one person?" but "how many trips before it breaks?" For a catalyst it is the same question.

## Once round {#sec:cbr-round}

::: figure fig:cbr-three-views {fig=t3-05-three-views-a-turn width=1}
One turn in three views: grey grains in a tube, one molecule on a crumb of metal, and a counter that goes up by one.
:::

Look at one place on a crumb of metal. A molecule lands on it. The metal takes the two atoms of hydrogen, and the changed molecule flies off. Now oxygen comes and takes the hydrogen away as water. The place is empty, as it was before. That was one *turn*.

::: figure fig:cbr-cycle {fig=t3-05-cycle-with-a-hole width=1}
Four steps make a turn. But there is a side door. Behind it the metal sits in a form that no molecule can wake.
:::

The four steps make a circle, and this is why the arrow of a catalyst is round. But no circle in a real vessel is tight. In each turn there is a small chance that the metal leaves it. Its grains grow together, or an atom of sulphur sits down on the place and stays, or the metal is washed out and gone. You have met these three ends as worn out, in @sec:cat-worn-out.

If the chance to go through the side door is one in a thousand for each turn, how many turns does one atom do? About a thousand, on average. It is the sum of the loop from @thm:svt-turns: what comes back 99.9 percent of the time works $1/0.001$ times.

## A number for a life {#sec:cbr-number-for-a-life}

Chemists who work with metals count the turns of a whole life. They call it the turnover number, and they write TON:
$$ \mathrm{TON} = \frac{\text{moles of product made}}{\text{moles of catalyst put in}}. $$ {#eq:cbr-ton}

Take care, the same name has two meanings. In the biochemistry of enzymes the turnover number is a *speed*, the turns of one enzyme in a second (@def:mmk-turnover-number). People who work with metals call this speed the turnover *frequency*, TOF, and give it for an hour. In this chapter TON is always the count of a life and has no unit.

A machine that is fast is not a machine that lasts. A catalyst with 10,000 turns in an hour that is dead after six minutes has done 1000. One with 10 turns in an hour that lives for a year has done 87,600. Which of them does the workshop want? The first one needs a smaller vessel, the second one less metal.

## Turns into grams {#sec:cbr-turns-into-grams}

Now we can turn the count into something that one can put on a balance.

::: theorem thm:cbr-metal-per-kilogram (Metal for one kilogram) {lean="none: two lines of counting with moles, and the text proves it"}
Let each atom of a metal make $\mathrm{TON}$ molecules of the product, and let all of them reach the bottle. Then one kilogram of product takes this mass of metal:
$$ m_\text{metal} = 1\ \mathrm{kg} \times \frac{M_\text{metal}}{M_\text{product} \cdot \mathrm{TON}}. $$ {#eq:cbr-metal}
:::

::: proof
One kilogram of product is $1\ \mathrm{kg}/M_\text{product}$ moles. By @eq:cbr-ton the catalyst needs $\mathrm{TON}$ times fewer moles, which is $1\ \mathrm{kg}/(M_\text{product} \cdot \mathrm{TON})$. Each mole of the metal weighs $M_\text{metal}$. The product of the two is the formula. If some product is lost on the way to the bottle, one needs more metal, and @exr:cbr-derive-with-return puts this in.
:::

::: example ex:cbr-turns-to-grams (From turns to grams)
The metal is palladium, 106.42 g for a mole, and the product has 150 g for a mole. How much metal goes in for one kilogram?

At 100 turns:
$$ m = 1000\ \mathrm{g} \times \frac{\qty{106.42}{}}{150 \times 100} = \qty{7.1}{}\ \mathrm{g}. $$
This is the answer to the question at the beginning: about as much as a coin of one euro. The rest follows by itself, because the turns stand below the line. Ten times the turns, a tenth of the metal:

| Turns | Palladium for 1 kg of product |
| -----: | ---------------: |
| 10 | 71 g |
| 100 | 7.1 g |
| 1000 | 0.71 g |
| 10,000 | 0.071 g |

*Look back.* A second way: 1 kg is $1000/150 = 6.67$ mol. At 100 turns they need 0.0667 mol of metal, and this is 7.1 g. A heavier product needs *less* metal for a kilogram, because a kilogram of it holds fewer molecules.
:::

::: figure fig:cbr-turns-to-grams {fig=t3-05-cbr-turns-to-grams width=1 interactive=cbr-turns-to-grams}
Palladium for one kilogram of product, against the number of turns. Both scales go up in steps of ten. On the screen you move the turns and the mass of the molecule.
:::

On paper with such scales the formula is a straight line that falls. From 10 to 100 turns you save 64 g. From 1000 to 10,000 you save only 0.64 g, and this step is often the harder one. Is it worth the work? That hangs on what a gram costs, and not only in money. We come to it in the next section.

## Why it needs no hill of its own {#sec:cbr-hills}

How can a crumb do so much? The old way has one high hill, and the few molecules that reach the top must have much energy at once. The catalyst offers another road. It has more hills, and each is low.

::: figure fig:cbr-hills {fig=t3-05-hill-with-and-without width=1}
One way over one high hill, and one way over three low ones. The two ends are the same. The heights are invented, and the picture says nothing about a real reaction.
:::

Both roads begin at the same height and end at the same height. So the heap of @ex:cbr-two-ways-to-oxidise does not shrink because a hill is lower. It shrinks because over the low hills one can use a *lighter carrier*. Oxygen was always the better reagent on paper. The catalyst lets it do in an hour what it would not do in a year.

## It dies slowly {#sec:cbr-dies-slowly}

A plant does not use its catalyst once. It fills the vessel, empties it, fills it again, and the same grains stay inside. After each batch a little less of them works.

::: figure fig:cbr-dies-slowly {fig=t3-05-it-dies-slowly width=1}
The share of a catalyst that still works, if each batch takes 1 percent or 5 percent of it. The points at one half lie at 69 and at 13.5 batches.
:::

Look at the two numbers, 1 and 5. They are small, and both sound harmless. After 69 batches the first catalyst has lost half of its work, and the second one after 14. A plant with three batches a day calls the lorry with new catalyst after three weeks in one case, and after five days in the other.

::: remark rem:cbr-not-used-up (What "not used up" means) {lean="none: a sentence about words"}
"A catalyst is not used up" is a sentence about *one turn*. It is no sentence about a year. In the equation of one turn the catalyst cancels. In the account of the plant it is a line like any other: so many grams bought, so many grams sent back, so many grams gone.
:::

::: figure fig:cbr-check-count {fig=t3-05-check-count-the-turns width=1}
Two amounts from the diary of an invented workshop, for one filling of the vessel. The upper bar is metal, the lower one is product.
:::

::: check chk:cbr-count (Check yourself)
1. Read the two amounts in @fig:cbr-check-count. How many turns did each atom of the metal do?
2. The product weighs 200 g for a mole, and the metal is palladium. How many grams of metal went in for one kilogram?
3. A salesman says: "Our catalyst does 5000 turns *in an hour*." What do you still need to know before you can tell how many grams you must buy?
4. A catalyst loses 2 percent in each batch. Is one half gone after 25 batches?
:::
