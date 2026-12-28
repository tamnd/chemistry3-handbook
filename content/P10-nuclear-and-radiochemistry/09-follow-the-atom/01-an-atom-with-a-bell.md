---
title: An Atom with a Bell
---

A shepherd in the fog cannot see her sheep. She hangs a bell on a few of them. The bell does not make a sheep run faster or eat more, and it does not matter which sheep wear one. When she hears where the bells are, she knows where the flock is.

Atoms cannot carry a bell, but some have one already. In this section you see who used them first, and you get four questions that tell you whether a mark is any good.

## An order that failed {#sec:fol-failed-order}

One day in 1911 George de Hevesy met Ernest Rutherford in the cellar of his laboratory. There lay several hundred kilograms of lead, and in it was something precious, called radium D. It was radioactive, but the lead took up its rays before they came out. If you are worth your salt, said Rutherford, try to separate the two.

Hevesy tried in many ways, for almost two years. *Nothing worked.* We know the reason today: radium D is lead. It is the isotope lead-210, and chemistry does not tell it from the other lead atoms.

Most people would have been sorry for the two years. Hevesy turned the failure round. If nothing can part radium D from lead, then radium D goes *wherever lead goes*. So it can be used to find lead. In his Nobel lecture he gives the sum. Mix one gram of lead with radium D, so that the whole gives a million units on your instrument. From now on one unit stands for a thousandth of a milligram of lead, wherever this lead may go [@hevesy1944].

::: definition def:fol-radioactive-tracer (Radioactive tracer) {concept=radioactive-tracer lean="none: a definition, with nothing to prove"}
A **radioactive tracer** is a small number of radioactive atoms that are mixed with many atoms of the same element in the same chemical form. When they decay, they show where the atoms of this element have gone.
:::

People also say *mark* or *marked atom*, and we do so from here on. You know the idea from Volume O3, where a heavy oxygen atom showed which bond had broken (@def:evi-labelling), and from Volume T6, where a dye ran through a vessel (@def:rtd-tracer-experiment). New is the way we see it: one decay after the other, and so a few atoms are enough.

::: figure fig:fol-three-views {fig=p10-09-three-views-a-tracer width=1}
Three views of the same tracer. What you see: a leaf that lay on a photographic film, and the dark places are those with the mark. What the atoms do: one carbon atom of a molecule is marked, and all others are not. What you count: a curve that rises while the mark comes in. Drawings of ours, with invented numbers.
:::

## Why it can work {#sec:fol-same-chemistry}

All of this rests on one law. You have used it since your first chemistry lesson, and here it carries the whole weight.

::: law law:fol-same-chemistry (Atoms of one element react alike) {evidence=xp:fol-bean lean="none: a law of nature, found by experiment"}
Atoms of one element with different masses take part in the same reactions and go the same ways, whether they are radioactive or not. Their speeds differ a little, because their masses differ. The difference is largest for hydrogen and small for heavy atoms.
:::

The reason is in the shell. Chemistry is what the electrons do, and the number of electrons follows from the charge of the nucleus. A nucleus with more neutrons has the same charge. And a nucleus that will decay tomorrow gives no sign of it today: *no nucleus gets older, it waits* (@sec:clk-no-memory).

The second half of the law is a limit, and @sec:fol-heavier is about it. For lead the masses differ by one or two parts in a hundred, and nobody has to think of it.

::: figure fig:fol-one-with-a-bell {fig=p10-09-one-with-a-bell width=1 interactive=one-with-a-bell}
A flock of sixty atoms goes from the water into a leaf, step by step. Six of them are marked. After each step the share of marked atoms that has arrived is near to the share of all atoms that has arrived, and not equal to it, for six are few. A model with invented numbers.
:::

## A bean that takes lead and gives it back {#sec:fol-bean}

Back to the plant. The mark was not radium D this time, but another isotope of lead that comes from thorium. It had the name thorium B, and today we call it lead-212.

::: experiment xp:fol-bean (Lead in the roots of a bean)
In 1923 George de Hevesy let the roots of a broad bean, *Vicia faba*, take up a minute amount of marked lead. Then he added much *unmarked* lead to the water. A large part of the marked lead left the roots again. Most other ions did this much less well than lead [@hevesy1944].
:::

The first part says that lead goes in. The second part says that it comes out again, and that other lead has taken its place. Before that time people had thought that an ion which is once in the root never goes back.

::: figure fig:fol-lead-up-and-down {fig=p10-09-lead-up-and-down width=1}
What the counter told about the roots of the bean, as a sketch without numbers. While the water has marked lead, the mark in the root rises. When unmarked lead takes its place in the water, the mark falls. The amount of lead in the root, the broken line, need not change at all. Drawn by us after the words of the lecture [@hevesy1944].
:::

Look at the last sentence of the caption. A balance would see *nothing* in the second half of this experiment. As many lead atoms come as go. Only the mark shows that anybody moves. This is the strongest thing that a tracer can do, and @sec:fol-form-stays lives from it.

A little later came phosphorus. Its isotope phosphorus-32 has a half-life of 14.27 days [@iaealivechart2026]. Bones, eggs, milk and all cells contain phosphorus, so a door opened to the living body. In wheat seedlings Hevesy and his co-workers found this: for each six phosphate ions that the root took up, one went back [@hevesy1944].

## Four questions for a mark {#sec:fol-four-demands}

Not each radioactive atom is a good tracer for each question. Ask four things.

*One: is it the same element, in the same form?* A mark for lead must be lead. And it must be the same *kind* of lead: ions among ions, or a sugar among sugars. A marked ion says nothing about lead metal in the same glass.

*Two: does the half-life fit?* If it is short, the mark is gone before you look. If it is long, few atoms decay while you count, and you need more of them. A good half-life is somewhere near the length of the experiment.

*Three: can you see it from where you stand?* Gamma rays go through a body or a steel wall, and a counter outside hears them. The electrons of carbon-14 or of tritium do not even get out of a thick sample. For them you have to bring the sample to the counter.

*Four: is it little enough?* A mark must not change what it watches. So few atoms are added that the amount of the element stays the same, and so few decays that the rays do no harm to the thing.

::: figure fig:fol-four-demands {fig=p10-09-four-demands width=1 kind=table}
The four questions, each with a mark that passes and one that fails. The half-lives are from the Live Chart of the International Atomic Energy Agency, rounded [@iaealivechart2026].
:::

The second question is worth a sum.

::: example ex:fol-enough-clicks (The same clicks from few atoms and from many)
*Question.* Two samples have 1000 decays in a second each. One has phosphorus-32 with a half-life of 14.266 days, the other has carbon-14 with 5700 years. How many marked atoms are in each? How many decay in a day?

*Plan.* The number of decays in a second is the number of atoms divided by the mean life $\tau$, and $\tau = t_{1/2}/\ln 2$ (@eq:clk-mean-life). So $N = \mathcal{A}\,\tau$.

*Work.* Phosphorus-32: $t_{1/2} = 14.266 \times 86\,400\ \mathrm{s} = 1.233 \times 10^6$ s, so $\tau = 1.778 \times 10^6$ s and
$$ N = 1000\ \mathrm{s^{-1}} \times \qty{1.778}{} \times 10^6\ \mathrm{s} = \qty{1.8}{} \times 10^9 . $$

Carbon-14: $t_{1/2} = 5700 \times 3.156 \times 10^7\ \mathrm{s} = 1.80 \times 10^{11}$ s, so $\tau = 2.60 \times 10^{11}$ s and $N = 2.6 \times 10^{14}$.

In a day of 86,400 seconds the carbon has $8.64 \times 10^7$ decays. The phosphorus has a few less, $8.43 \times 10^7$, for it gets weaker by 4.7 percent on this day.

*Check.* The two numbers of atoms are to each other as the two half-lives: $5700 \times 365.25/14.266 = 146\,000$. And $2.6 \times 10^{14}/(1.8 \times 10^9)$ is 146,000 too, before rounding.

*What it means.* Both samples click equally often. The carbon needs 146,000 times as many atoms for it, and next year it will still click as today. Yet even $2.6 \times 10^{14}$ atoms of carbon-14 are only 6 billionths of a gram. So the fourth question, *is it little enough*, has the answer yes for both.
:::

The counter does not see each decay. If it counts three in ten, all counts are smaller by this factor, and the comparison stays.

::: check chk:fol-does-it-fit (Does the mark fit?)
@fig:fol-check-fit shows five questions, each with a mark that somebody proposes.

1. Which two marks have the wrong half-life for their question? Is it too short or too long?
2. Which mark is the wrong element?
3. Which mark cannot be heard from outside?
4. For which question does the mark fit?
5. Take one of the four that do not fit, and propose a better mark from the tables of this chapter.
:::

::: figure fig:fol-check-fit {fig=p10-09-check-does-it-fit width=1 kind=table}
For @chk:fol-does-it-fit. The questions are invented. Half-lives rounded from the Live Chart [@iaealivechart2026].
:::
