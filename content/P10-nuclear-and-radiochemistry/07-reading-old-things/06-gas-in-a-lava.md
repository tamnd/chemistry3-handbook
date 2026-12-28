---
title: Gas in a lava
---

Many old finds lie in soil that has no zircon and no carbon that still counts. But volcanoes were near. Their ash fell on the land in layers, and one can date a layer above the find and one below it. Which clock does an ash or a lava have? It carries potassium, as nearly all rocks do. And one kind of potassium makes a gas.

## The melt forgets, the stone remembers {#sec:old-melt-and-stone}

One potassium atom in 8,500 is potassium-40. It decays with a half-life of 1,248 million years, and it has two ways out. In 89.3 of 100 decays it becomes calcium-40, in 10.7 of 100 argon-40 [@iaealivechart2026]. Calcium-40 is no use to us, for rocks are full of it anyhow. Argon is a noble gas. It makes no bonds.

::: figure fig:old-gas-escapes-gas-stays {fig=p10-07-gas-escapes-gas-stays width=1}
In the melt an argon atom finds its way out. In the cold crystal it sits between the other atoms and cannot get past them. The clock begins when the stone sets.
:::

In a hot melt an argon atom moves until it comes to the surface and is gone. In a cold crystal the gaps between the atoms are too narrow for it. It stays where its mother stood. *So the eruption sets the clock to zero, and the cold stone starts it.*

## Only a tenth is a daughter {#sec:old-only-a-tenth}

You could now put argon and potassium into @eq:old-daughter-to-mother. But then something would be missing. Behind each argon atom stand more decays than one: for 107 atoms of argon there have been 1,000 decays. So the number of decayed mothers is the number of argon atoms divided by 0.107:
$$ t = \frac1\lambda\,\ln\!\left(1+\frac{1}{\qty{0.107}{}}\,\frac{N(\ce{^{40}Ar})}{N(\ce{^{40}K})}\right) . $$ {#eq:old-argon}
Here $\lambda$ belongs to *all* decays of potassium-40, for both ways empty the same store. In the problem @exr:old-two-ways-out you derive this line by line.

::: example ex:old-lava (A lava between two layers of bones)
*The question.* An invented lava has 0.0039 atoms of argon-40 for each atom of potassium-40. When did it set?

*The mean life.* $1248/\ln 2 = 1800$ million years.

*Decays for each mother that is left.* $0.0039/0.107 = 0.0364$.

*The age.* $1800\ln 1.0364 = 64$ million years.

*Look back.* It is a small time for this clock, a twentieth of its half-life. The mother has hardly become less, and the age is nearly in proportion to the argon. This is also the way to test the arithmetic without a logarithm: $1800\times0.0364 = 66$.
:::

The bones above this lava are younger than 64 million years, and those below it are older. *No bone was dated, and still we know something about all of them.* So the remains of early humans in the Olduvai Gorge got their age. They lie between layers of volcanic ash of about 1,750,000 years [@usgsclocks2001].

## A little argon from the air {#sec:old-argon-from-the-air}

What can go wrong? Think about how small the amounts are. One gram of potassium makes about $1.1\times10^{14}$ atoms of argon in a million years. As a gas this would fill four thousandths of a cubic millimetre. Air is almost one percent argon, and nearly all of it is argon-40. *So half a cubic millimetre of air in a crack holds as much argon-40 as a million years of decay.* For a young lava the air is the main danger.

::: figure fig:old-argon-against-time {fig=p10-07-argon-against-time width=1}
The argon that a lava has collected, for each atom of potassium-40, against its age. The second curve shows what one reads when a little argon from the air is taken for argon from decay. A model.
:::

Can one tell the two apart? The atoms of argon-40 look the same, wherever they come from. But air has a companion for them. For each 296 atoms of argon-40 it brings one of argon-36, and the decay of potassium makes no argon-36 at all [@wikipediapotassiumargon2026]. *Count the argon-36, multiply by 296, and take the result off.* It is the background of this method, just as you subtract the background of a counter.

There is a second check, and it is about the start. Did all the gas leave the melt? Lava that comes out at the bottom of the sea sets within minutes, under the weight of the water. Some of it was known to be young, and it still showed up to 43 million years, because old argon had been locked in [@wikipediapotassiumargon2026]. So one tests several minerals of the same lava. If they started from zero, they agree. If a rock was warm again later, gas got out, and the age is too young. Again there are two faults, with two directions.

## Which clock for which age? {#sec:old-which-clock}

A clock is useful when neither the mother nor the daughter is too rare to count. For a clock that counts the mother that is left, about ten half-lives are the end: $2^{-10}$ is a thousandth. For a clock that counts the daughter, the *beginning* is the difficult part, because a few daughters are lost among those from outside. The daughters are there for ever.

::: figure fig:old-which-clock-for-which-age {fig=p10-07-which-clock-for-which-age width=1}
What reaches how far. Two of the five need no decay at all. Each step of the axis is a factor of 1,000.
:::

@fig:old-which-clock-for-which-age shows the five that you have met. They overlap, and that is the best thing about them. Wood with counted rings tests radiocarbon. Radiocarbon tests a young ash. Potassium and uranium test each other in one rock. *We trust the ages of old things because clocks that know nothing of each other agree, and because we know what it means when they do not.*

::: check chk:gas-in-a-lava
1. A stone has 0.020 atoms of argon-40 for each atom of potassium-40. How old is it? Do it first in your head, with proportion, and then with the formula.
2. In @fig:old-argon-against-time, why do the two curves run apart on the left and together on the right?
3. Somebody wants to date a dinosaur bone of 70 million years with radiocarbon. How many half-lives is that? What would a laboratory find if it tried, and where would this come from?
:::
