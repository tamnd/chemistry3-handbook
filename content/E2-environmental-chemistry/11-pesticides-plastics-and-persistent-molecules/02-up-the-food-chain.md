---
title: Up the Food Chain
---

## A salt marsh on Long Island {#sec:pop-marsh-story}

In the 1960s George Woodwell, Charles Wurster and Peter Isaacson collected living things in a salt marsh on the south shore of Long Island, close to New York. There was DDT in the soil of the marsh. They looked for DDT and its products in what lived there, from the plankton to the birds.

In the plankton they found 0.04 parts in a million. In a ring-billed gull they found 75 [@woodwell1967].

::: figure fig:pop-food-chain {fig=e2-11-food-chain width=1}
A food chain in the marsh, with the lowest and the highest value of the study [@woodwell1967]. The steps between are drawn without a number, because we read only the summary of the paper, and three arrows do not mean that the chain has three steps. The animals are not to scale.
:::

One part in a million of a body is one milligram in one kilogram. So in a gull of half a kilogram there were about 40 mg. It is not much to look at: a pinch of salt weighs several times more. But nobody gave the gull a spoonful of DDT. It ate fish. Where did the DDT get so thick?

::: example ex:pop-marsh (From the plankton to the gull)
From 0.04 to 75 parts in a million: how large is the factor? And how large is one step, if all steps are alike? How many there are is not known to us, so take four, and then five.

A guess first: from a few hundredths to nearly a hundred. That is more than a thousand.

The sum: $75/0.04 = 1900$. In powers of ten this is $\log 1900 = 3.3$. One of four steps has the factor $1900^{1/4} = 6.6$, and one of five has $1900^{1/5} = 4.5$.

*What this means:* no single step has to be a wonder, because five times five times five grows fast. But the steps of the marsh were not alike. The birds had ten to a hundred times more than the fish [@woodwell1967], so the last step was much larger than 6.6, and the steps below it were smaller.
:::

::: figure fig:pop-chain-ladder {fig=e2-11-chain-ladder width=1}
The first and the last value of the marsh on a scale of powers of ten, and the steps that a chain of four equal steps would have. The filled dots are measured [@woodwell1967]. The line with the rings is computed, and nobody measured it. In the marsh the last step was larger than the line shows.
:::

## Eat much, lose little {#sec:pop-eat-much}

Think of a pike. In a year it eats many times its own weight in small fish. What becomes of them? Most of the flesh is burnt. It leaves the pike as carbon dioxide and water, and this is what the pike lives on. A small part becomes new pike.

The DDT in the small fish goes another way. The pike cannot burn it, because there is no tool for it. It does not dissolve in water, so it hardly leaves with the urine. It goes to the place where it dissolves best, into the fat, and there it stays. So the food goes through, and the DDT is left behind, like the salt in a pan from which the water boils away (@fig:pop-eat-much).

::: figure fig:pop-eat-much {fig=e2-11-eat-much-lose-little width=1}
Ten small fish go in, and each has one dot of DDT. What they were made of leaves as carbon dioxide and water, or becomes a little new fish. The dots do not leave. A drawing with invented numbers.
:::

::: definition def:pop-biomagnification (Biomagnification) {lean="none: a definition"}
**Biomagnification** is the rise of the concentration of a substance from the food to the animal that eats it. The factor of one step is the concentration in the animal divided by the concentration in its food.
:::

A factor below one is possible too. Then the animal has less than its food, and nothing rises.

## The balance of an animal {#sec:pop-balance}

When does it rise, and by how much? An animal is a box from Chapter 1. It has one tap and more than one drain.

- *The tap* is the food. Let the animal eat the share $f$ of its own mass each day, and let the share $a$ of the substance in the food get through the wall of the gut into the body. With the concentration $c_\mathrm{food}$ in the food, each kilogram of animal takes in $a f c_\mathrm{food}$ in a day.
- *The first drain* is loss: what the body changes or sends out. It takes the share $k$ of what is there, each day.
- *The second drain* is growth. No molecule leaves, but the animal becomes larger, and the same amount is spread over more flesh. If the animal grows by the share $g$ each day, the concentration falls by this share.

When tap and drains are equal, nothing changes any more. Chapter 1 calls this the steady state. Then $a f c_\mathrm{food} = (k + g)\,c$, and the factor of one step is

$$ \frac{c}{c_\mathrm{food}} = \frac{a f}{k + g}. $$ {#eq:pop-step}

Read it before you use it. Above the line stands what the animal eats, and below the line what it loses. The octanol-water ratio is not in the formula. It hides in $k$: what sits in the fat hardly leaves. And a substance for which the body has a tool has a large $k$, however well it dissolves in fat. Fat itself is such a substance. We eat it each day, and we burn it.

::: example ex:pop-one-step (A bird and two substances)
A bird eats a tenth of its mass in fish each day. Eight tenths of a substance in the fish get into its body. It is grown up, so $g = 0$. What is the factor, if the half-life in the bird is 100 days? And if it is one day? The numbers are invented, and they are of the right size for a bird that eats fish.

A guess first: in 100 days the bird eats ten times its own mass. That can go up.

The sum: $k = 0.693/100 = 0.00693$ per day, and the factor is $0.8 \times 0.1/0.00693 = 11.5$. For one day $k$ is 0.693, and the factor is 0.12.

*What this means:* one property has changed, the loss, and the bird has twelve times more than its food, or an eighth of it. Up the chain the first substance grows like money with interest, and the second one is lost on the way.
:::

And a hawk that eats such birds? Its food has already 11.5 times as much, and its own factor comes on top. So the last animal of a long chain has the most. It is also the animal of which there are the fewest.

## Where it rises, and where it does not {#sec:pop-where-it-rises}

A second chain was measured far from any factory. In the north of Canada lichen grows on the rocks and takes in what the air brings. Caribou eat the lichen, and wolves eat the caribou. A report of 1997 found that the caribou had up to 10 times as much of the PCBs as the lichen, and the wolves nearly 60 times as much [@epapops2026]. This is a factor of 10 for the first step and of 6 for the second.

What must be true, so that a substance rises from step to step? Turn @eq:pop-step into words. It must get in, so $a$ must not be too small. It must not be changed, so there is no tool in the animal. And it must not find a way out. For a fish the water is a way out: what dissolves in water leaves through the gills. A substance with $\log K_\mathrm{ow} = 1$ hardly stays.

*Then why do PFAS rise?* They do not collect in fat. PFOS and its relatives have an end with a charge, and in the blood they hold on to proteins, above all to albumin [@olsen2007]. And what the kidney of a person lets out, it takes back again [@li2018]. It is another hiding place with the same result: $k$ is small. The rule is about the loss, and not about the fat.

People also stand at the end of a chain. This chapter is no reason to stop eating fish, and no reason to stop breastfeeding. Such questions belong to your doctor or to the public health office, and not to a chemistry book.

::: check chk:pop-chain
@fig:pop-check-chain shows two substances in one chain of four steps.

1. Which of the two is the one that dissolves well in water? How do you see it?
2. Read the factor of one step for the other one.
3. The animals at the top begin to have young that grow fast. What happens to the factor of the top step, if everything else stays the same?
:::

::: figure fig:pop-check-chain {fig=e2-11-check-chain width=1}
For @chk:pop-chain. Two substances, P and Q, in water plants, snails, small fish and large fish. The numbers are invented.
:::
