---
title: Muscle and Lactate
---

A muscle has the same two pyruvate and the same two full trays. It does without the first step of yeast. No gas leaves. The hydride goes onto the pyruvate at once.

## One step is enough {#sec:fer-one-step}

The enzyme is *lactate dehydrogenase*. The C=O in the middle of pyruvate takes the hydride on its carbon and an H⁺ on its oxygen (@fig:fer-one-step):

$$ \ce{CH3COCOO- + NADH + H+ -> CH3CH(OH)COO- + NAD+} \qquad \Delta G^{\circ\prime} = -\qty{25.1}{}\ \text{kJ/mol} $$ {#eq:fer-lactate-step}

::: figure fig:fer-one-step {fig=b2-06-one-step-to-lactate width=1}
One step from pyruvate to lactate. The hydride comes from the tray, and the H⁺ comes from an acid group of the enzyme. Compare it with @fig:fer-hydride. The move is the same.
:::

Who does this? A muscle in a sprint does it, and a red blood cell does it all day long, because it has no mitochondria. The bacteria in sour milk do it, too. All of them have a good reason: the step is short, and no carbon atom is lost.

Add this step two times to @eq:gly-net:

$$ \ce{C6H12O6} + 2\,\text{ADP}^{3-} + \ce{2HPO4^2-} \to \ce{2CH3CH(OH)COO-} + 2\,\text{ATP}^{4-} + \ce{2H2O} $$ {#eq:fer-lactate}

::: example ex:fer-lactate (How far does it fall?)
Glycolysis with its 2 ATP falls by 74.0 kJ/mol for each glucose under standard conditions at pH 7. *How large is the fall as far as lactate? How large would it be if no ATP were made?*

*Solution.* Two lactate are made, so
$$ -\qty{74.0}{} + 2 \times (-\qty{25.1}{}) = -124\ \text{kJ/mol}. $$
The two ATP hold $2 \times 30.5 = 61$ kJ/mol of what would fall otherwise. Without them the way from glucose to lactate falls by $-124 - 61 = -185$ kJ/mol.

*Check.* The electrons: 24 in the glucose, and $2 \times 12$ in the lactate. The carbon: 6 and $2 \times 3$. No tray is left over.
:::

*A side note.* In this book we write −25.1 kJ/mol for the last step. Then its constant at 25 °C is $K' = e^{25.1/2.479} = 2.5 \times 10^4$. Do not read from it that a cell holds only lactate and no pyruvate. The quotient has the trays in it as well. With a thousand empty trays for each loaded one, the two sides are at rest with a few tens of lactate for one pyruvate.

## Count the H⁺ {#sec:fer-count-protons}

You may have heard that a hard run makes "lactic acid", and that the acid comes from the sugar. Take a pencil and look for the H⁺ in @eq:fer-lactate. There is none. Not on the left, and not on the right.

::: example ex:fer-no-proton (Where does the acid come from?)
*Show with the charges that @eq:fer-lactate needs no H⁺. Then let the cell use the two ATP, and add up again.*

*Solution.* The charge on the left is $2(-3) + 2(-2) = -10$. On the right it is $2(-1) + 2(-4) = -10$. They agree, so no H⁺ is missing (@fig:fer-charges).

Now the muscle works and uses both ATP. This is @eq:adp-hydrolysis, two times:
$$ 2\,\text{ATP}^{4-} + \ce{2H2O} \to 2\,\text{ADP}^{3-} + \ce{2HPO4^2-} + \ce{2H+}. $$
Here are the H⁺, one for each ATP. The sum of both lines is
$$ \ce{C6H12O6 -> 2CH3CH(OH)COO- + 2H+}. $$

*Check.* Charge of the sum: 0 on the left, and $-2 + 2 = 0$ on the right.
:::

::: figure fig:fer-charges {fig=b2-06-charges-on-both-sides width=1}
Each ion with its charge. The two sides of @eq:fer-lactate have the same sum, so there is no room for an H⁺.
:::

Follow the H⁺ along the path. For each glucose, steps 1 and 3 of glycolysis set one free each, and step 6 sets two free. Step 10 takes two up. So two are left over at pyruvate, and the last step takes these two up. The last step makes the cell *less* acid, and not more.

And the sour muscle? Both lines are true at the same time (@fig:fer-where-acid). As long as ATP is made as fast as it is used, two lactate and two H⁺ appear for each glucose. Read the sum, and the acid comes with the lactate. Read the steps, and it comes from the ATP that is used. *Counting cannot tell you which step deserves the blame*, because in such a muscle neither goes without the other.

::: figure fig:fer-where-acid {fig=b2-06-where-the-acid-comes-from width=1}
Two boxes and one sum. In the left box sugar becomes lactate and no H⁺ appears. In the right one the ATP is used and two H⁺ appear. The muscle runs both.
:::

## A quarrel among good books {#sec:fer-the-quarrel}

This subject was argued for years. In 2004 Robergs and two colleagues wrote that there is no support for the sentence that making lactate makes the muscle acid. The H⁺ come when ATP is used, they said, and the lactate step helps the cell [@robergs2004]. In the next year an answer stood in the same journal. Its title says that lactic acid is still the real cause [@boning2005]. We could read the summary of the first paper and only the title of the second one.

In 2021 Robergs came back to it. He wrote that a part of the critique had been right, and he did the count again with many more reactions [@robergs2021]. In a real cell the ions are not whole numbers. At pH 7 phosphate is a mixture of $\ce{HPO4^2-}$ and $\ce{H2PO4-}$, magnesium sits on ATP, and phosphocreatine takes up H⁺ when it gives its group away.

What can you take home? Three sentences that hold whichever book you open:

- At the pH of a cell the product is the ion, lactate. There is about one molecule of lactic acid for each thousand ions.
- The step from pyruvate to lactate takes up an H⁺.
- Sugar to lactate *with the ATP used* gives one H⁺ for each lactate.

::: check chk:fer-the-acid
@fig:fer-check-acid has three processes as lines of ions. The H⁺ are left out.

1. Find the H⁺ for each line from the charges.
2. Which of the lines makes the water more acid, and which one less?
3. A muscle makes 10 mmol of lactate and uses all the ATP that comes with it. How many mmol of H⁺ appear?
4. In a red blood cell somebody blocks the use of ATP, but sugar still goes to lactate for a moment. Does the cell get sour in this moment?
:::

::: figure fig:fer-check-acid {fig=b2-06-check-the-acid width=1}
For @chk:fer-the-acid. Three lines with ions. The place of the H⁺ is empty.
:::
