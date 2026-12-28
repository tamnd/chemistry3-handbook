---
title: The stairs
---

A table says that four of the ten steps go *up* in a living red blood cell. Another line of the same table says that the cell runs this path all day long. Both cannot be true. Before you look for the error, you need the whole stairway in front of you.

## Add the steps {#sec:gly-add-the-steps}

::: law law:gly-sum-of-steps (The steps add up) {evidence=lab:gly-ten-steps lean="none: a sum of differences of a function of state"}
The Gibbs energies of the steps of a path add up to the Gibbs energy of the whole path. A step that runs twice counts twice. This holds for the standard values, and it holds for the values in a cell.
:::

The reason is simple. What one step makes, the next one uses. So in the sum everything in between drops out, and only the first and the last substances remain (@sec:cou-same-mole).

| Step | $\Delta G'^\circ$, standard | $\Delta G$, in the red cell | How often |
| ---- | ---- | ---- | ---- |
| 1 | −16.7 | −33.9 | 1 |
| 2 | +1.7 | −2.9 | 1 |
| 3 | −14.2 | −18.8 | 1 |
| 4 | +23.9 | −0.2 | 1 |
| 5 | +7.6 | +2.4 | 1 |
| 6 | +6.3 | −1.3 | 2 |
| 7 | −18.9 | +0.1 | 2 |
| 8 | +4.4 | +0.8 | 2 |
| 9 | +1.8 | +1.1 | 2 |
| 10 | −31.7 | −23.0 | 2 |

Table: The ten steps in kJ/mol, for one run of each step [@wikipediaglycolysis2026]. The last column but one is computed again from the concentrations, at 37 °C and with 1000 NAD⁺ for one NADH.

::: figure fig:gly-stairs {fig=b2-05-stairs-two-ways width=1}
The ten steps as a stairway for one glucose. *Grey:* standard values. *Green:* in the red blood cell. The grey stairway climbs and falls. The green one is flat, with three deep steps.
:::

Compare the two in @fig:gly-stairs. The standard stairway has a wall in the middle, the cut. It would be a hard way to run. In the cell the wall is gone. The concentrations have settled so that nearly every step is close to rest.

::: example ex:gly-whole (The whole path, two ways)
*Add the ten steps for one glucose, standard and in the cell. Then compute the second sum again without the steps.*

*Solution.* Steps 1 to 5 count once and steps 6 to 10 twice:
$$ -\qty{16.7}{} + \qty{1.67}{} - \qty{14.2}{} + \qty{23.9}{} + \qty{7.56}{} + 2 \times (\qty{6.30}{} - \qty{18.9}{} + \qty{4.4}{} + \qty{1.8}{} - \qty{31.7}{}) = \qty{-74.0}{kJ/mol}. $$
In the cell the same sum gives −98.0 kJ/mol. Now without the steps. In the quotient of @eq:gly-net stand only the ends:
$$ Q = \frac{(\qty{5.1}{} \times 10^{-5})^2 \times (\qty{1.85}{} \times 10^{-3})^2}{(\qty{5.0}{} \times 10^{-3}) \times (\qty{1.4}{} \times 10^{-4})^2 \times (\qty{1.0}{} \times 10^{-3})^2} \times \frac{1}{1000^2} = \qty{9.1}{} \times 10^{-5}. $$
So $\Delta G = -74.0 + 2.579 \ln(9.1 \times 10^{-5}) = -74.0 - 24.0 = \qty{-98.0}{kJ/mol}$.

*Check.* The amounts of the nine substances in between do not appear, and they must not.
:::

## Three gates {#sec:gly-three-gates}

Here is the answer to the question from the start of the chapter. In a red cell the *first* step gives off the most for one run, 33.9 kJ/mol. If you chose the last one, you are right for one *glucose*: it gives 23.0, but it runs twice, and that makes 46.0. If you chose the cut, the word misled you. It sounds like a blow, and it is nearly at rest.

Three steps are far from rest: 1, 3 and 10. Add them for one glucose: $-33.9 - 18.8 - 46.0 = -98.7$ kJ/mol. That is the whole fall! The other seven add up to nothing, within one kJ/mol.

What does this mean for the flow? A step near rest runs in both directions nearly equally often, with a small surplus one way. If somebody takes its product away, it follows. Such a step does not decide anything. The three steep steps run one way only. They are like three gates in a long corridor, and behind each of them nobody comes back. A cell that builds glucose again has to go round these three with other reactions. And a cell that sets the speed of the path does it here (Chapter 13).

::: figure fig:gly-climb {fig=b2-05-stairs-two-ways width=1 interactive=climb-the-stairs}
The stairway in the cell. On the screen you change two ratios, NAD⁺ to NADH and ATP to ADP. Which step turns uphill first when the trays fill up? What do many ADP do to the whole fall?
:::

## Four steps that cannot be right {#sec:gly-cannot-be-right}

Steps 5, 7, 8 and 9 have a plus sign in the cell. A reaction with a plus sign runs backwards. But the path runs forwards, in this same cell. So at least one number in each of these lines is a little wrong. The page says so itself: some of the concentrations are not accurately known.

How wrong would they have to be? For step 8, +0.8 kJ/mol, the quotient is too large by a factor of $\mathrm{e}^{0.8/2.579} = 1.4$. If the true amount of the product were 0.022 mmol/L and not 0.03, the sign would be gone. For step 5 it is a factor of 2.5. These are small errors for substances that a cell makes and uses up all the time. They can change while one opens the cell.

Look at 1,3-bisphosphoglycerate too, with 0.001 mmol/L. One digit! The true value may be anything from 0.0005 to 0.0015. This moves step 6 and step 7 by up to 1.8 kJ/mol, one up and the other down.

::: figure fig:gly-four-above {fig=b2-05-data-four-above-zero width=0.97}
The seven steps near rest, for one run. The bars show what happens if each concentration may be wrong by a factor of two at the worst, all in the same bad direction. All seven bars reach below zero.
:::

The law gives you a tool: *in a path that runs, no step may have a plus sign*. If one has, a number is wrong or the model is. You need no new measurement to see this. You will use the tool in @lab:gly-ten-steps, and in @exr:gly-another-cell on numbers that somebody made up.

## How sure is the sum? {#sec:gly-how-sure}

The standard values have doubts of their own. The table above comes from a textbook. In 2011 a group took 686 entries from measurements on 33 reactions of cells and looked for the one set of values that fits them all best [@li2011]. For pH 7, 37 °C and the salts of a muscle cell this set gives −88 kJ/mol for the whole path, where our table gives −74. This is a difference of 14 kJ/mol. For one run the two largest are in step 9, with 6.3 kJ/mol down, and in step 10, with 4.5 up. Step 9 runs twice, so it has the largest part of the 14. Some of the difference is no fault of anybody: our table holds for 25 °C, and it does not say which salts were there. A group that measured the steps anew in 2021 also writes that the values in the literature are uncertain for most reactions [@greinert2021].

Do the main sentences of this chapter survive? With the second set of values the whole path falls even further. The first and the last step stay the steep ones. The cut stays a step that is bad at 1 mol/L and possible in a cell. What does *not* survive is the third digit. So read −98.0 as "about −100, and perhaps −110".

::: figure fig:gly-check-stairs {fig=b2-05-check-the-stairs width=0.95}
For the check below. The stairway of an invented path with five steps, in a cell that is alive.
:::

::: check chk:the-stairs
1. In @fig:gly-check-stairs, which steps are gates? Which step cannot be right?
2. The ATP : ADP ratio of a red cell falls from 13 to 1.3, and nothing else changes. By how much does $\Delta G$ of the whole path change? (Count the ATP of @eq:gly-net.)
3. A friend says: "The standard value of the cut is +23.9, so I leave this step out, for it cannot run." What do you answer in two sentences?
4. Why does the amount of fructose 6-phosphate not appear in $\Delta G$ of the whole path?
:::

## Names of the enzymes {#sec:gly-names-of-enzymes}

Now that you know the jobs, the names are easy to carry. Most of them say what the enzyme does.

| Step | Enzyme | What the name says |
| ---- | ------------------------------------ | ------------------------------------ |
| 1 | hexokinase | *kinase*: moves a phosphate from or to ATP; *hexo*: a sugar with six carbon atoms |
| 2 | glucose 6-phosphate isomerase | *isomerase*: same atoms, other order |
| 3 | phosphofructokinase | puts a phosphate on a fructose |
| 4 | aldolase | cuts an aldol |
| 5 | triosephosphate isomerase | the same for the pieces of three |
| 6 | glyceraldehyde 3-phosphate dehydrogenase | *dehydrogenase*: takes a hydride |
| 7 | phosphoglycerate kinase | named for the way back |
| 8 | phosphoglycerate mutase | *mutase*: moves a group inside a molecule |
| 9 | enolase | makes an enol |
| 10 | pyruvate kinase | named for the way back, which it hardly ever goes |

Table: The ten enzymes [@wikipediaglycolysis2026].

::: figure fig:gly-map {fig=b2-05-map-glycolysis width=0.97}
The map of this volume with its first street in strong black. At the end of it stand pyruvate and two loaded trays. In the next chapter a cell without oxygen has to empty them.
:::
