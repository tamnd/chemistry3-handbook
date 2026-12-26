---
title: Slower Than the Water
---

## Stop and go {#sec:wst-slower}

Two people walk through a street with shops. They walk equally fast. One of them stops at every third window. After an hour the other one is far ahead.

A molecule of solvent in the ground is the one that likes windows, only that it likes nothing. It bumps into the brown skin on a grain, stays there for a while, shakes loose, and is in the water again. When it is in the water it goes as fast as the water. When it is at the grain it goes not at all.

::: figure fig:wst-stop-and-go {fig=e2-12-stop-and-go width=1}
A look between the grains. Blue: water and a salt that is never held. Red: molecules of a solvent. At this moment six of ten are in the water, and four sit on a grain. A drawing with counted dots.
:::

So everything hangs on one share: how much of its time does it swim? And if a great many molecules do this, the share of the *time* is the share of the *molecules* that are in the water at any moment. You can count that with $K_\mathrm{d}$ from Chapter 2.

Take one litre of ground. It has $\varepsilon$ litres of water, and $\rho$ kilograms of dry soil. For each part in one litre of water there are $K_\mathrm{d}$ parts at one kilogram of soil. So in the water there are $\varepsilon$ parts, at the grains there are $\rho K_\mathrm{d}$, and all together there are $\varepsilon + \rho K_\mathrm{d}$.

::: law law:wst-retardation (The retardation factor) {evidence=xp:wst-borden-held lean="none: holds only if holding and letting go are fast"}
$$ R_\mathrm{f} = \frac{\text{speed of the water}}{\text{speed of the substance}} = 1 + \frac{\rho\,K_\mathrm{d}}{\varepsilon} $$ {#eq:wst-retardation}
$R_\mathrm{f}$ is the **retardation factor**. It is 1 for a substance that is never held, and larger for all others. It has no unit.
:::

The index f is there because a plain $R$ is the gas constant. The law needs one condition: holding and letting go must be fast compared with the walk.

::: example ex:wst-slower (The solvent under the yard)
The sand is poor: 0.04 percent of it is organic carbon. For tetrachloroethene $\log K_\mathrm{oc}$ is about 2.4 [@atsdrtetrachloroethylene2019]. A litre of this ground has 1.85 kg of dry sand and 0.30 L of water. How far does the solvent go in a year?

A guess first: such a poor sand holds hardly anything. Then the solvent is about as fast as the water?

The sum: by @law:mvl-organic-carbon, $K_\mathrm{d} = 0.0004 \times 10^{2.4} = 0.10$ L/kg. Then $R_\mathrm{f} = 1 + 1.85 \times 0.10/0.30 = 1.62$. The water goes 53 m in a year, and the solvent goes $53/1.62 = 33$ m.

*What this means:* there is so much more sand than water in the ground that even a weak hold counts. And here is the answer to half of the question of this chapter. In fifty years the front has gone 1.6 km. The water that was under the pipe in 1970 is a kilometre further on.
:::

In such a poor sand the law of the brown part is at its limit, and bare grains hold a little too. So 1.62 is a computed number, and not a measured one.

::: experiment xp:wst-borden-held (How far they stayed behind)
At Borden the factors were measured. For five organic substances they lay between 1.5 and 9.0. And they did not stand still: in two years some of them grew, by up to 150 percent [@roberts1986]. A molecule that has more time finds deeper hiding places in the grain.
:::

::: example ex:wst-ddt-does-not-walk (The one that stands still)
In a brown field soil DDT has a $K_\mathrm{d}$ of about 3000 L/kg (@ex:mvl-ddt-soil). How far would it go with the same water?

A guess first: three thousand times 1.85, divided by 0.3. Almost not at all.

The sum: $R_\mathrm{f} = 1 + 1.85\times3000/0.30 = 18{,}500$. In a year $53/18{,}500$ m, which is 3 mm. In fifty years it is 14 cm.

*What this means:* with DDT there is no plume to speak of. It stays where it fell, and digging it out is a sensible thought. For the solvent, a hole at the source catches only what still lies there. The front is 1.6 km away.
:::

::: figure fig:wst-three-fronts {fig=e2-12-three-fronts width=1}
How far three substances have come after one year under the yard. From above: a salt that is never held, the solvent, and DDT. Computed with @eq:wst-retardation. The soft edge is an assumption: some paths between the grains are longer than others.
:::

## Two rinses {#sec:wst-two-rinses}

Back to the pot of salty sand. Say that the sand holds one litre of salty water. You add two litres of clean water and stir. Now the salt of one litre is in three. You let two litres drain, and one litre stays in the sand. It has one third of the salt.

::: figure fig:wst-two-rinses {fig=e2-12-two-rinses width=1}
The pot before the first rinse, after it, and after the second one. The red share is the salt that is still in the sand: all of it, one third, one ninth. Computed.
:::

The second round does the same with what is left: one third of one third, or one ninth. So it is about a tenth, the second answer. After ten rounds it is $(1/3)^{10}$, about 17 millionths. It gets less and less, and there is no round after which it is nothing. You met this in Chapter 1 (@lab:wdg-wash-out). In @lab:wst-salty-sand you can try it with a few seeds as judges.

## Why the pump runs and runs {#sec:wst-pump}

In 1982 every decision for ground water in the American programme for the worst places contained the same plan: drill wells, pump the water up, clean it above the ground [@carroll2024]. It is called *pump and treat*. It is rinsing, with a hill in place of a pot. So it should be enough to pump the water of the plume out a few times, shouldn't it?

::: figure fig:wst-pump {fig=e2-12-pump-and-wait width=1}
What comes out of a pumped well, on a scale of powers of ten. Dashed: what we would get if the ground were a stirred pot. Line: a model with a second, slow store that holds 2 percent. Computed from invented numbers. Real curves have this shape.
:::

@fig:wst-pump shows what happens in place of that. At first the number falls fast, and everybody is pleased. Then the curve bends, and it crawls. This part has a name: the *tail*. Three things feed it.

- *The grains.* What is held must let go first. The cleaner the water, the more slowly the rest comes.
- *The source.* Drops of solvent lie in the ground and dissolve a little into each litre that passes. As long as a drop is there, the water behind it is not clean.
- *The clay.* Beside the sand there are layers with almost no flow. In the dirty decades the solvent crept into them. When the sand is clean, it creeps out again, as slowly as it went in.

Each of these has been seen. At Borden a team pumped at a small test place for 550 days. In the wells of the plume the solvent fell by more than four powers of ten, with a long tail, and in the well at the source it stayed at a level [@rivett2006]. At another place the source was shut in behind walls in 1994. In wells 330 m further down the solvent fell from between 5000 and 30,000 µg/L to between 200 and 2000 in two to three years. Then clay took over as the source. The authors compute that the water there will be above the limit for centuries [@chapman2005].

So is pumping useless? No. It holds a plume in its place while somebody thinks. And in some places it works to the end: at the Firestone site in California 25 wells ran from 1986 to 1992, the goals were reached, and the wells were taken away [@epapumpguide2021]. The guide for citizens says "from a few years to several decades". Before you believe a year, ask what lies in the ground.

::: check chk:wst-tail
1. A pump has run for five years. The water that comes up is now 100 times cleaner. The owner wants to switch off. What do you want to know first?
2. The pump stands still for a year, and then a sample is taken. Do you expect more solvent or less than on the last day of pumping? Why?
:::
