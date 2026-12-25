---
title: A Bathtub of Waste
---

## Where the lorry goes {#sec:wst-lorry}

The bin is empty again. Where is what was in it? For one country we can look it up. In 2018 the households, shops and offices of the United States threw away 292 million short tons, or 265 million tonnes. Half of that was buried (@fig:wst-where). In 1960 it had been 94 percent [@epawastefacts2026].

::: figure fig:wst-where {fig=e2-12-where-waste-goes width=1}
What became of household waste in the United States in 1960 and in 2018, in percent of the mass. "Food" is food waste that went other ways than compost, to animals for example. Numbers from the EPA [@epawastefacts2026], the office for the environment of that country.
:::

Buried where? The old answer was a hole at the edge of the town. The new answer is a building. It has a floor, drains, a chimney and a roof. It only looks like a hill.

## A floor against the rain {#sec:wst-floor}

Rain falls on the waste and runs down through it. On its way it picks up what dissolves: salt from the soup, ammonium from rotten food, a little metal, a little of each thing that anybody ever threw in. What comes out below is brown and smells. It is called *leachate*. With no floor it would go straight to the ground water.

::: figure fig:wst-landfill {fig=e2-12-landfill-cut-open width=1}
A landfill cut open. From below: clay, a sheet of plastic, gravel with pipes, the waste in layers with soil between them, and a cover. Pipes take the leachate out below and the gas out above. A drawing, not to scale.
:::

In the United States a new landfill needs a floor of two parts that lie on each other [@cfrliner2026]. The upper part is a sheet of plastic, 1.5 mm thick if it is polyethylene. The lower part is clay, pressed together, at least 0.6 m of it. On top of the sheet there are pipes that take the leachate away, so that it never stands deeper than 30 cm.

Why two parts? The sheet lets nothing through, but it can get a hole. The clay has no holes, but it lets a little through. How little? The rule names a number for it: at a slope of one, water may not go through the clay faster than $10^{-9}$ m/s. Suppose that the sheet is gone. The water stands 0.3 m deep, and the clay is 0.6 m thick, so the push is $(0.6 + 0.3)/0.6 = 1.5$ times as large as at a slope of one. Then $1.5 \times 10^{-9}$ m go through in a second, and that is 47 mm in a year. So a clay floor is no lid. It is a very narrow drain, and it wins time.

## Dinner without air {#sec:wst-gas}

What do microbes do with paper and potato peel deep in the hill? In the first months there is still air between the bags, and they burn the food as we do, to carbon dioxide and water. Then the oxygen is used up. Typically within less than a year other microbes take over, and they make two gases at once [@epalandfillgas2026]. For cellulose:

$$ \ce{(C6H10O5)_{n}} + n\,\ce{H2O} \longrightarrow 3n\,\ce{CO2} + 3n\,\ce{CH4} $$ {#eq:wst-gas}

Half carbon dioxide, half methane. The gas of real landfills is close to that [@epalandfillgas2026]. Nobody else is left to take electrons, so carbon takes them from carbon: one half of the atoms goes up to $+4$, and the other half goes down to $-4$.

::: example ex:wst-landfill-gas (One kilogram of paper)
How much methane can come out of 1 kg of dry cellulose, if all of it rots without air?

A guess first: half of the carbon goes into methane. A few hundred grams?

The sum: one unit $\ce{C6H10O5}$ has 162.1 g/mol. So 1000 g are 6.17 mol. Each unit gives 3 methane, so 18.5 mol. This is $18.5 \times 16.04 = 297$ g, or 0.30 kg. At 25 °C a mole of gas has 24.5 L, so it is 0.45 m³.

*What this means:* a newspaper of 200 g could fill a large bin bag with methane. It does not have to. In samples that were dug out of an old landfill in California, only 19 percent of the methane came that the sum promises, and in some none at all [@wang1994]. Wood fibre that is wrapped in lignin, or dry, keeps its dinner to itself.
:::

Methane in air can burn, and it holds back heat. That is why wells stand in the hill. They suck the gas out, and it is burnt in a flame or in an engine. In 2022 landfills for household waste gave 14.4 percent of the methane that people caused in the United States [@epalandfillgas2026].

## Four ways out {#sec:wst-four-ways}

Now walk around the hill in your head, and ask at each side: what can leave here?

| Way out | What leaves | The guard | What the guard cannot do |
| --- | --- | --- | --- |
| down | leachate | the floor of plastic and clay, and the pipes on it | last for ever |
| up | methane and carbon dioxide, with traces that smell | wells and a flame, and the cover | catch all of it |
| over the side | dust, paper, plastic bags | a layer of soil on the waste, often each day, and a fence | work in a storm before the soil is on |
| with the rain that runs off | mud, and what sticks to it | a ditch around the hill, and the cover | help when the ditch is full |

Each guard is there for one way only. A better floor does nothing for the gas. And a perfect cover makes the floor's work easy, because where no rain goes in, no leachate comes out.

::: check chk:wst-guard
@fig:wst-check-guard shows three landfills. At each of them one guard has failed.

1. Which guard is it at A, at B and at C?
2. At which of the three would people in a village notice something first, and with what?
3. At which one would nobody notice anything for years?
:::

::: figure fig:wst-check-guard {fig=e2-12-check-guard width=1}
Three landfills, and at each one a guard that has failed. The arrows show what leaves. A drawing for @chk:wst-guard.
:::

## The day after the last lorry {#sec:wst-after}

One day the hill is full. A roof goes on it, with grass. Is it over?

Put it into the box of Chapter 1. The waste is a store, and the methane is the drain. The EPA computes it with a first-order loss: each year the same share of what can still become gas becomes gas. For a landfill that gets more than 25 inches of rain in a year, that is 640 mm, it takes 4 percent a year, and for a dry one 2 percent [@epaap42landfill1998]. The half-lives are 17 and 35 years.

::: figure fig:wst-after {fig=e2-12-after-it-is-closed width=1}
The gas of two landfills that were filled evenly for 20 years and then closed. Computed with the equation and the two constants of the EPA [@epaap42landfill1998], in parts of the highest rate that a landfill with this supply could ever reach. The grey field is the 30 years of care that the rule of the United States asks for [@cfrpostclosure2026]. The curves are a model.
:::

Look at the grey field in @fig:wst-after. In the United States the owner has to look after a closed landfill for 30 years: keep the roof whole, take the leachate, watch the ground water and the gas [@cfrpostclosure2026]. The office in charge can make this time shorter or longer. After 30 years the wet hill has still 30 percent of the gas that it had on its last day, and the dry one has 55 percent. The plastic sheet will be one or two generations old. The waste does not know that the thirty years are over.

*How good is the model?* The EPA compared its sums with 21 real landfills. The computed gas was between 38 and 492 percent of the measured gas [@epaap42landfill1998]. So believe the shape, and do not bet on the number.

The best kilogram is the one that never comes here. The peel can become compost, where air gets in and hardly any methane is made. The can goes back into the furnace. And something that should never be in the bin at all is the old can of solvent, paint or weed killer in the cellar. It goes to the public collection point, in its own container and with its label [@epahhw2026].
