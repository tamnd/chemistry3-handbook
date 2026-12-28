---
title: A Partner or a Pull
---

There are two honest ways to run a step that goes uphill in the table. The first one changes the *reaction*. The second one changes only the *mixture*. People mix them up all the time, and both are called "coupling" on a bad day. After this section you will tell them apart with one question.

## The first way: share a molecule {#sec:fre-shared-molecule}

Ammonia in a cell is a thing that has to be put somewhere safe. The cell hangs it on glutamate, an amino acid, and makes glutamine out of it. The books of the volume on amino acids know both of them. In the table this goes far uphill. Two laboratories measured the whole reaction with ATP at pH 7 and 37 °C, and without the share of ATP some +12 kJ/mol remain from the one and +16 from the other [@noor2013]. We take the middle:

$$ \text{glutamate} + \ce{NH3} \to \text{glutamine} + \ce{H2O} \qquad \Delta G^{\circ\prime} = \qty{+14.1}{kJ/mol}. $$ {#eq:fre-glutamine}

The cell uses ATP for it. And now comes the sentence that sounds so good and explains nothing: "ATP splits, and the energy drives the reaction." How? Think of two reactions in one beaker (@fig:fre-side-by-side). In the one, water takes a phosphate from ATP. In the other, glutamate and ammonia should join. The first one gives off heat, and the beaker gets a little warmer. The second one notices nothing. No molecule of the one has ever met a molecule of the other. Each of them goes to its own place of rest, as if the beaker were two beakers.

::: figure fig:fre-side-by-side {fig=b2-02-two-side-by-side width=1}
Two reactions in one beaker that share nothing. The first one runs down and warms the water. The second one stays where it was.
:::

For a real coupling the two must *share a molecule*. One makes it, the other one uses it up. You know this condition from @def:cou-coupled. The enzyme glutamine synthetase does it in two steps [@wikipediaglutaminesynthetase2026]:

1. ATP hands its last phosphate to *glutamate*, not to water. ADP and glutamyl phosphate are made.
2. Ammonia pushes the phosphate out and takes its place. Glutamine and free phosphate are made.

Look for the shared molecule in @fig:fre-shared-molecule. It is glutamyl phosphate. It is the product of the first step and the start of the second one, and it never leaves the enzyme in between. Neither "ATP and water" nor "glutamate and ammonia" ever happens here. They are two lines in a book, and the enzyme does something else.

::: figure fig:fre-shared-molecule {fig=b2-02-shared-molecule width=1}
How glutamate gets its ammonia. The phosphate goes from ATP to glutamate, and then the ammonia takes its place. The molecule in the frame is shared by both steps.
:::

*Why may we then add the two lines of the book?* Because the Gibbs energy forgets the path. The start is the same and the end is the same, whether you go through glutamyl phosphate or not. It is the rule of @sec:nut-same-ends once more, now with $G$.

::: example ex:fre-partner (Glutamine with ATP and without)
The joining of ammonia to glutamate has +14.1 kJ/mol, and ATP with water has −30.5 kJ/mol, both at pH 7. What are the two constants at 37 °C, with ATP and without it?

*Without ATP:* $K' = e^{-14.1/2.579} = 0.0042$. At rest there is next to no glutamine.

*With ATP:* the sum is $14.1 - 30.5 = -16.4$ kJ/mol, and water drops out:
$$ \text{glutamate} + \ce{NH3} + \text{ATP} \to \text{glutamine} + \text{ADP} + \text{phosphate}, \qquad K' = e^{\qty{16.4}{}/\qty{2.579}{}} = 580. $$

The place of rest has moved by a factor of $580/0.0042$, about 140,000.

*How sure?* The two laboratories found 270 and 1233 for the constant with ATP, and 580 lies between them. That is a doubt of 2 kJ/mol, or a factor of 2 in each constant. The signs are safe, and the digits 5 and 8 are not.
:::

What has changed is the *equation*. On the right there are now ADP and phosphate as well. It is another reaction, with another constant. This is the mark of the first way.

## The second way: take the product away {#sec:fre-pull}

Now a step that has no partner at all. A turns into B, and the table says +10 kJ/mol. ATP is nowhere to be seen. But B has a neighbour, an enzyme that turns B into C, and it is fast. Each B that appears is gone at once (@fig:fre-neighbour).

::: figure fig:fre-neighbour {fig=b2-02-neighbour-pulls width=1}
A neighbour that takes B away. Above, without the neighbour, B heaps up until as many molecules go back as go forward. Below, B stays rare, and there is hardly anything that could go back. Numbers of particles are invented.
:::

Nobody gives energy to the first step. Nobody pushes. B is rare, that is all, and with a rare product $Q$ is small. If it is smaller than $K'$, the step runs forward (@law:fre-distance-from-rest).

::: example ex:fre-pull (How thin must the product be?)
A step has +10 kJ/mol. How thin must the product be to make it run at 37 °C? And how large is $\Delta G$, if the product is a thousand times thinner than the start?

*The border.* $K' = e^{-10/2.579} = 0.021$. So B has to be below 0.021 times A, and that is 48 times thinner.

*A thousand times thinner.* $\Delta G = 10 + 2.579 \times \ln 0.001 = 10 - 17.8 = -7.8$ kJ/mol.

So "50 times" was the right guess in the question at the beginning. A hill of 10 kJ/mol is not a high one.
:::

The same thing works from the other side. If the step before heaps up A, the ratio falls as well. Biochemists speak of a *push* then. In numbers there is no difference between push and pull. Only the ratio counts.

::: figure fig:fre-pull-and-push {fig=b2-02-pull-and-push width=1}
Three steps in a row, A to B to C to D. Above: the standard values, with a hill in the middle. Below: the concentrations that turn each step downhill, on a scale of logarithms. All the numbers are invented.
:::

::: figure fig:fre-pull-moves {fig=b2-02-neighbour-pulls interactive=pull-and-push width=1}
Change the speed of the neighbour and the hill of the first step. Watch how thin B gets, how $\Delta G$ follows, and how much flows. A is held at 1 mmol/L. It is a computed model.
:::

*How far can a pull go?* Take +30 kJ/mol. $K'$ is $8.9 \times 10^{-6}$, so with 1 mmol/L of A the product must stay below 9 nmol/L. A red blood cell has a volume of 90 femtolitres, and in it this would be some 500 molecules. An enzyme which has to find so few of them is slow. So a pull is good for hills up to 15 or 20 kJ/mol. For more than that a cell takes a partner.

## One question tells them apart {#sec:fre-one-question}

@fig:fre-partner-or-pull puts the two ways side by side. The question is: *does the name of another molecule appear in the equation of this step?* If yes, it is a partner. If no, it is a pull.

::: figure fig:fre-partner-or-pull {fig=b2-02-partner-or-pull width=1}
Two ways to run uphill. A partner changes the reaction and its constant. A pull leaves both as they are and changes the mixture.
:::

| | A partner | A pull |
| ------------ | ---------------------------- | ---------------------------- |
| What is shared | a molecule on the enzyme, such as glutamyl phosphate | the product, which swims in the water of the cell |
| The equation of the step | gets new names on both sides | stays the same |
| $K'$ of the step | becomes another one | stays the same |
| $Q$ of the step | has more factors in it | becomes small |
| The price | ATP becomes ADP | the neighbour has to go further down |
| It fails when | ATP is used up | the neighbour stops |

The last but one line is worth a second look. A pull is not free. The neighbour gets a thin B to work with, and a thin start makes *its* own $\Delta G$ less negative. What the first step wins, the second one pays. Over the whole row the sum is what it is.

Most of the paths in this volume use both ways. In glycolysis ATP is a partner in two steps, and between them there is a step that only gets pulled. It is the one from the opening of this chapter.

A study asked teachers at colleges how they explain what ATP does here, and many spoke of a release or a transfer of energy [@franovic2023]. We have read only the summary. If you explain it to somebody, name the shared molecule. Then nothing is left in the dark.

::: check chk:fre-partner-or-pull
@fig:fre-check-partner has four short stories from an invented cell.

1. Which of them are partners, which are pulls, and which one is neither?
2. Name the shared molecule in each partner.
3. In which story would the step stop, if the next enzyme were missing?
:::

::: figure fig:fre-check-partner {fig=b2-02-check-partner-or-pull width=1}
For @chk:fre-partner-or-pull. Four stories, with invented molecules X, Y, Z and W.
:::
