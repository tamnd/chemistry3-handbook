---
title: Four corners
---

So far we have spoken as if a material *had* its strength, as copper has its atomic mass. You look the number up in a table, and there it is. But a strength is not a thing of this kind. One experiment is enough to see it.

## Two bars from one melt {#sec:phn-two-bars}

In 1963 three engineers of NASA wanted to know how metals get tired under loads that come again and again. For this they took bars of a steel with the number 4130. It is iron with about 0.3 percent of carbon and a little chromium, manganese, silicon and molybdenum. All the bars came from one and the same melt. Then the bars were divided. One half was heated and cooled in such a way that it ended *soft*. The other half was heated and cooled in another way and ended *hard*. Before the main work they pulled three bars of each kind until they broke [@smith1963].

| Mean of three bars | Soft | Hard | Hard : soft |
| -------------------------------- | ------ | ------ | ------ |
| yield strength, MPa | 779 | 1358 | 1.74 |
| tensile strength, MPa | 896 | 1427 | 1.59 |
| area lost at the place of the break, % | 67.3 | 54.7 | 0.81 |
| modulus (how stiff), GPa | 221 | 200 | 0.91 |

Table: One melt of steel 4130 after two histories, from [@smith1963]. The report has pounds and inches, and we have changed the units.

Was your guess among them? The hard bars carry 59 percent more than the soft ones. No atom was added, and none was taken away. If you had only the formula, you could not tell the two apart.

Look at the last two rows as well. The soft bars get thinner before they break, so they give more warning. And the modulus, which says how stiff the steel is, has hardly moved: 10 percent, and the report has rounded it to two digits. Some numbers listen to the history of a bar, and others do not.

::: example ex:phn-one-steel (Three sources, one name)
*The question.* You look for "the strength of steel 4130". The two bars that a class pulled in 2025 gave 452 and 486 MPa [@schuster2026]. A report of 1951 has 807 MPa for a sheet [@grover1951]. How far apart are they? And who is wrong?

*Solution.* $807/486 = 1.66$ and $807/452 = 1.79$. The two bars of the class differ by a factor of $486/452 = 1.08$. With the hard bars of the table, the largest number is $1427/452 = 3.2$ times the smallest one.

*Look back.* Nobody is wrong. The report says that its sheet had been heated, cooled and heated again before the test. For the bars of the class nobody wrote down what had been done to them. So we *think* that the history is the reason for the distance between 1951 and 2025, and we cannot show it. For the two kinds of bars from one melt we can. This is why the word "same melt" in the report is worth so much.
:::

::: figure fig:phn-one-steel {fig=m3-01-one-steel-two-strengths width=1}
The tensile strength of steel 4130 in three sources. Each dot is a bar, or the mean that a report gives. The name beside the dots is always the same. Data from [@schuster2026; @grover1951; @smith1963].
:::

Even the name is wider than it looks. "4130" allows 0.28 to 0.33 percent of carbon and 0.8 to 1.1 percent of chromium [@wikipedia41xx2026]. A name is a fence around many steels. It says nothing about their past.

## The four words {#sec:phn-four-words}

What do we have to know, then, to know a material? People who work with materials use four words. They draw them as the corners of a figure with a line from each to each.

::: definition def:phn-four-corners (The four corners) {concept=four-corners-of-materials lean="none: four words and their order, with nothing to prove"}
The **four corners** of a material are:

*Process.* All that has been done to it: melted, cooled, rolled, pulled, heated again.

*Structure.* What sits where, from the atoms up to the pores that you can see.

*Property.* A number that a test gives for the material, in a named state and under named conditions.

*Performance.* How well the part does its job, in use and over time.
:::

::: figure fig:phn-corners {fig=m3-01-four-corners width=1 interactive=four-corners}
The four corners, filled in for the steel of the two bars. Below is what one does, left is what this makes, right is what a test finds, and at the top is the job. On the web you go from corner to corner in steps.
:::

The arrows have a direction. The *process* makes a *structure*. The structure gives the *property*. The property, together with the shape of the part, decides about the *performance*. You can go round only this way. Nobody can turn a knob with the label "strength". What a works can turn is the heat, the speed, the pull. All the rest follows.

And the *question* runs the other way. It begins at the top. What is the job? Which property does it ask for, and how much of it? Which structure has this property? By which process does one get this structure? A chemist who makes a new solid begins below and climbs. An engineer who needs a part begins above and climbs down. They meet in the middle, at the structure. That is where this volume spends most of its time.

## What is different inside? {#sec:phn-look-inside}

The report of 1963 shows no picture of the inside of its bars. So we have to say what is known about such steels, and we draw it as a model.

When a hot steel is cooled fast, its atoms have no time to sort themselves. The carbon is caught where it does not fit. If the steel is then heated once more, not so hot, the carbon can move a little. It comes together with iron in tiny grains of a hard compound. More heat makes fewer and coarser grains [@wikipediatempering2026]. So the two kinds of bars have the same iron and the same carbon, and in one of them the grains are small and close, in the other they are coarser and further apart.

::: figure fig:phn-look-inside {fig=m3-01-look-inside-both width=1}
A model of the inside of the two bars. Dark: grains of the compound of iron and carbon. Both squares have the same dark area, so they have the same amount of carbon. A row of atoms that glides from left to right gets stuck far more often in the left one. Not a picture of the bars of the report.
:::

Why does this matter? A metal bends when rows of atoms glide (@sec:phn-why-give-way). A hard grain in the way stops a row. Many small grains stand closer together than a few large ones, so the way from one to the next is short, and it takes a higher stress to get on. The *bonds* are the same in both bars. That is why the stiffness is nearly the same, for it comes from the bonds. How a row gets past a grain is a subject of Volume M8. Here one sentence is enough: *strength is decided in the middle, between the atom and the part.* Chapter 2 is about this middle.

## The arrow that is missing {#sec:phn-missing-arrow}

::: figure fig:phn-wrong-arrow {fig=m3-01-wrong-arrow width=1}
A short cut that does not exist. From the name one jumps to the number, and the two corners below are left out.
:::

Now you see what is wrong with "the strength of steel". It is an arrow from the name to the property, and it leaves out process and structure (@fig:phn-wrong-arrow). When a table gives a strength, it should also give a *state*. In "aluminium alloy 6061-T6" the T6 is not a decoration. It is the process in short, a treatment with a number. In this volume no strength stands without a state, except where the source did not give one. Then we say so.

## Which corner made the surprise? {#sec:phn-which-corner}

The four words are also good for finding a fault. A part has failed, or it does not do what the table promised. Go round the corners and ask at each of them.

1. *Process.* Was something done to it that was not planned? Was it heated, bent, left in the sun?
2. *Structure.* Is something inside that should not be there, a crack, a hole, a wrong grain?
3. *Property.* Was the number measured in this state, in this direction, at this temperature?
4. *Performance.* Did the job ask for this property at all?

A rubber ring that closes well in summer may leak in winter. Its process and its structure are as before. The table with its strength was made in a warm room, and nobody had looked at which temperature it was measured. The surprise sits in the third corner.

::: check chk:corners-of-a-solid
1. @fig:phn-check-corner tells four short stories. Which corner made the surprise in each of them?
2. Two spoons have the same formula, and one is easier to bend. Which of the four corners can be equal in both, and which one cannot?
3. Somebody finds a strength for "brass" in a table, with no other word. Which question do you ask first?
:::

::: figure fig:phn-check-corner {fig=m3-01-check-which-corner width=1}
For the check question 1. Four stories, all of them invented.
:::
