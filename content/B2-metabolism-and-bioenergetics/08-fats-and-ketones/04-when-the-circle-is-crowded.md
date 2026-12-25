---
title: When the Circle Is Crowded
---

## Many guests and few helpers {#sec:ket-crowded}

It is early in the morning. Your last meal is long ago, and the liver has a double task. It burns fat for itself, and it sends glucose into the blood for the cells that cannot do without it.

It makes this glucose from small molecules, and the road leads through oxaloacetate. So oxaloacetate leaves the circle. You know from @sec:cit-dry what this means: *fewer helpers.* At the same time β-oxidation brings one acetyl group after the other. They all want to join an oxaloacetate, and there is not enough of it.

::: figure fig:ket-crowded {fig=b2-08-crowded-circle width=1}
The liver after a night. Acetyl groups come in from fat, and oxaloacetate goes out to make glucose. The acetyl groups that find no helper join each other.
:::

An acetyl group cannot leave the mitochondrion on its coenzyme A, and coenzyme A itself is scarce. If all of it were loaded, β-oxidation would stop, for act 4 needs a free one. The liver needs a way out.

## Three small travellers {#sec:ket-travellers}

The way out is the oldest trick of this volume. Two acetyl groups join, head to tail, as in every Claisen condensation. In the sum:

$$ \text{2 acetyl-CoA} + \ce{H2O} \longrightarrow \text{acetoacetate} + \text{2 CoA-SH} + \ce{H+} $$ {#eq:ket-make}

(The liver makes a small detour. A third acetyl group helps, and it comes back at the end [@wikipediaketogenesis2026].)

Acetoacetate has four carbon atoms, a charge, and no coenzyme A. It dissolves in water and can travel in the blood. Two more molecules come from it. If it takes two H from NADH, its C=O becomes an OH, and it is *3-hydroxybutyrate*. And if it loses its $\ce{CO2}$, *acetone* is left. Look at @fig:ket-travellers and find out why this goes by itself: the C=O stands at the right distance from the carboxylate.

::: definition def:ket-ketone-body (Ketone body) {lean="none: a definition"}
A **ketone body** is one of three small molecules that the liver makes from acetyl coenzyme A: acetoacetate, 3-hydroxybutyrate and acetone. The first two are fuel for other organs.
:::

::: figure fig:ket-travellers {fig=b2-08-three-small-travellers width=1}
The three travellers. Acetoacetate is the first. The other two are made from it, one with two electrons more and one with a $\ce{CO2}$ less.
:::

The name is old and not a good one. They are no bodies but molecules in a solution, and 3-hydroxybutyrate is not even a ketone. We keep it because everybody does.

Who eats them? Heart, muscle and brain do. The *liver* does not. It lacks one enzyme, the one that puts coenzyme A back on acetoacetate [@wikipediaketonebodies2026]. That sounds like a mistake of nature, and it is the point of the whole thing. A cook who eats all that he cooks sends nothing to the tables.

::: figure fig:ket-liver-brain {fig=b2-08-liver-makes-brain-uses width=1}
One organ makes, others use. The liver turns fat into small molecules that dissolve. The brain turns them back into acetyl groups.
:::

For the brain this is a great help. It gets nearly no energy from long fatty acids. When glucose is short, ketone bodies give it a part of what it needs, and after a long time a large part. Some glucose it needs always [@wikipediaketonebodies2026].

::: example ex:ket-one-ketone (What is a traveller worth?)
How many ATP does a brain cell get from one 3-hydroxybutyrate?

*Back to the ketone:* the two H go to NAD⁺. One round tray, 2.5 ATP.

*The handle:* coenzyme A comes from succinyl coenzyme A. In the cycle this thioester would have paid for a GTP (@sec:cit-around). So it costs 1.

*Cut:* act 4 makes two acetyl groups from it, and this is $2 \times 10 = 20$ ATP.

*Together:* $20 + 2.5 - 1 = 21.5$ ATP. For acetoacetate it is $20 - 1 = 19$.

*Is it sensible?* Half an acetoacetate stands for one acetyl group and gives 9.5 instead of 10 ATP. The journey costs 5 percent.
:::

What does the journey cost a whole palmitic acid? Its eight acetyl groups make four acetoacetates. Each of them costs one ATP at the other end. So 102 ATP arrive and not 106.

## Ketone bodies in health and in illness {#sec:ket-health}

Ketone bodies are not a sign that something is wrong. A healthy liver makes them whenever its glycogen runs low, and healthy organs burn them. A hormone keeps watch. *Insulin* tells the fat cells to let go of less fat, and it slows the door for long chains (@sec:ket-handle) [@wikipediaketogenesis2026]. So the flow stays small.

There is an illness in which this signal is missing. In diabetes of type 1 the body makes no insulin, or nearly none. Without treatment nothing holds the flow back. Ketone bodies then rise many times higher than in any fast. Look at @eq:ket-make: each acetoacetate brings an H⁺. The blood becomes acidic, and this threatens life. *It is an emergency and needs a doctor at once* [@medlineplusketoacidosis2026]. This book gives no numbers for it, and nobody can judge it from a page.

So one word stands for two different things. In a healthy body the ketone bodies are a fuel with a tap. In the illness the tap is gone.

## A ratio that shows a tray {#sec:ket-ratio}

Acetoacetate and 3-hydroxybutyrate differ by two electrons, and one enzyme in the mitochondrion moves them to and fro:

$$ \text{acetoacetate} + \ce{NADH} + \ce{H+} \rightleftharpoons \text{3-hydroxybutyrate} + \ce{NAD+} $$ {#eq:ket-ratio}

Suppose that this step is near equilibrium, and that the pH does not change. Then the law of mass action says

$$ \frac{[\text{3-hydroxybutyrate}]}{[\text{acetoacetate}]} = K' \times \frac{[\ce{NADH}]}{[\ce{NAD+}]}. $$

You cannot look into a mitochondrion of the liver. But the two acids come out into the blood, and there one can measure them. *The ratio outside tells of the ratio inside.* If the trays in the liver are twice as full, this ratio is twice as large (@fig:ket-ratio).

::: figure fig:ket-ratio {fig=b2-08-ratio-shows-the-tray width=1}
The ratio of the two acids against the ratio of full and empty trays. Both are relative to a starting state of 1. Computed from the law of mass action.
:::

You did something like it in Chapter 6, where lactate and pyruvate showed the trays outside the mitochondrion.

::: check chk:ket-travellers
@fig:ket-check-travellers shows a scheme with four arrows. One of them does not exist in the body.

1. Which one, and what is missing there?
2. In which arrow does an H⁺ come out into the blood?
3. A red blood cell has no mitochondria. Can it burn ketone bodies?
:::

::: figure fig:ket-check-travellers {fig=b2-08-check-travellers width=1}
For @chk:ket-travellers. Four arrows, and one that is wrong.
:::
