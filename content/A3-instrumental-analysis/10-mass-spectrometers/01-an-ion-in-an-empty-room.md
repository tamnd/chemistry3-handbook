---
title: An Ion in an Empty Room
---

## Five boxes once more {#sec:msp-five-boxes}

Every instrument of this volume has a source, a sample, a selector, a detector and a number. Here the order is a little different: the sample comes first, and the source works on it.

::: definition def:msp-mass-spectrometer (Mass spectrometer) {lean="none: the name of an instrument"}
A **mass spectrometer** is an instrument that makes ions from a sample, sorts them in an empty room by their mass for each charge, and counts them.
:::

Three verbs: make, sort, count. Remember one more thing. It *moves* ions, and it weighs nothing. There is no pan and no spring in it. All that it knows is how an ion moves when a field pulls at it.

This is why a molecule without a charge does not exist for this instrument. It drifts through the room, and a pump takes it away.

## How empty is empty? {#sec:msp-how-empty}

An ion on its way must not hit anything. Each hit turns it aside or breaks it. So how far does a particle fly in a gas, until it hits the next one?

::: figure fig:msp-crowded-and-empty {fig=a3-10-crowded-and-empty width=1}
The same ion in air and in a vacuum. In air it is pushed from one side to the other, and it does not come far. In the empty tube it flies straight on.
:::

Think of a molecule as a flying disc. Another molecule is hit when its centre lies inside of a certain area $\sigma$ around the path. For small molecules this area is about 0.5 nm². Now let the molecule fly for a way $\ell$. It sweeps out a tube with the volume $\sigma\ell$. When there are $n$ molecules in one cubic metre, there are $n\sigma\ell$ molecules in this tube. The first hit comes when this number is about 1. In a gas where all molecules move, there is one more factor, the root of 2. With $n = p/k_\mathrm{B}T$ the mean way is

$$ \ell = \frac{k_\mathrm{B}T}{\sqrt{2}\,\sigma\,p} . $$ {#eq:msp-mean-way}

It goes with one over the pressure. Nothing else in the formula can be changed much.

::: example ex:msp-mean-way (From a room to a vacuum)
How far does a molecule fly between two hits at 25 °C, with $\sigma = \qty{0.50}{nm^2}$: in air of $10^5$ Pa, and at $10^{-3}$ Pa?

*In air.* $k_\mathrm{B}T = \qty{1.381e-23}{J/K} \times \qty{298}{K} = \qty{4.12e-21}{J}$. So
$$ \ell = \frac{\qty{4.12e-21}{J}}{\qty{1.414}{} \times \qty{0.50e-18}{m^2} \times \qty{1e5}{Pa}} = \qty{5.8e-8}{m} . $$
This is 58 nm, less than a thousandth of the thickness of a hair.

*In the vacuum.* The pressure is $10^8$ times smaller, so the way is $10^8$ times longer: 5.8 m.

*How good is it?* A table gives 68 nm for air [@wikipediameanfreepath2026]. The area $\sigma$ is an estimate, and different kinds of hits have different areas. We need only the power of ten.
:::

::: definition def:msp-vacuum (Vacuum) {lean="none: a definition of a word, with nothing to prove"}
A **vacuum** is a room with so little gas in it that the mean way between two hits is longer than the room.
:::

This is a definition for our purpose. "Empty" does not mean that nothing is there. At $10^{-3}$ Pa one millilitre still holds $2.4 \times 10^{11}$ molecules. The crowd is still a crowd, but the room between its members has become large.

::: figure fig:msp-mean-way-against-pressure {fig=a3-10-mean-way-against-pressure width=1}
The mean way against the pressure, from @eq:msp-mean-way. Both axes go in steps of ten. The dashed line is a tube of one metre.
:::

Is a mean way of 5.8 m enough for a tube of 1 m? A mean is a mean, and some ions are hit earlier. The part that comes through without a hit is $\mathrm{e}^{-1/5.8} = 0.84$. So 84 of 100 ions fly undisturbed. At $10^{-2}$ Pa it would be 18 of 100, and at 0.1 Pa none of ten million.

::: check chk:msp-empty
Use @fig:msp-check-how-empty.

1. Which of the three marked pressures is good enough for a tube of 1 m, and which one for a cell of 1 cm?
2. A small leak lets the pressure in the tube rise from $10^{-3}$ to $10^{-2}$ Pa. How long is the mean way now?
3. A friend says: "The pump sucks the ions to the detector." What do you answer?
:::

::: figure fig:msp-check-how-empty {fig=a3-10-check-how-empty width=1}
For @chk:msp-empty. Three pressures on the line of the mean way.
:::

## Two ways to make an ion {#sec:msp-two-sources}

A molecule of caffeine has no charge. The first box has to give it one.

::: figure fig:msp-knock-or-spray {fig=a3-10-knock-or-spray width=1}
Two sources. On the left a fast electron meets a molecule in the empty room. On the right a drop with a charge gets smaller at the door, until ions leave it.
:::

**Knock.** You know this way from @sec:mas-ionise.

::: definition def:msp-electron-ionization (Electron ionization) {lean="none: the name of a process"}
In **electron ionization** a fast electron hits a molecule of a gas in the vacuum and knocks an electron out of it. The ion has the charge +1, and it often breaks.
:::

The electrons have 70 eV, much more than a bond holds. So the molecule often breaks, always in a similar way, and its pieces can be compared with a library. For this source the substance must be a gas. It fits behind a gas chromatograph.

**Spray.** Many substances do not become a gas. They burn or fall apart first, as sugar does in a pan. For them there is a second way. The solution comes out of a fine needle. Between the needle and the door of the instrument there is a voltage of some thousand volts. It pulls the liquid into a pointed cone, and from the point small drops fly away. Each of them carries more positive ions than negative ones.

::: definition def:msp-electrospray (Electrospray) {lean="none: the name of a process"}
In an **electrospray** a voltage draws a solution into fine drops with a charge. The drops dry in a gas, and ions of the dissolved substance stay behind.
:::

What happens to a drop that dries? It loses molecules of water, and it keeps its charges. They come closer and closer together and push each other away. There is a limit, and Lord Rayleigh computed it in 1882. Beyond the limit the drop throws out fine jets of still smaller drops. This goes on until ions stand free in the gas [@wikipediaelectrospray2026]. Over the last step there are two models, and for small molecules most people think that the ion leaves the drop by itself.

The ion that you find is not the molecule without an electron. In water with a little acid there are many $\ce{H+}$ ions, and one of them sits on the caffeine:

$$ \ce{C8H10N4O2 + H+ -> C8H11N4O2+} . $$ {#eq:msp-protonated}

It has the mass of the molecule and of one proton, 195.0877. Nothing was knocked out, and it hardly breaks. A large molecule can take ten or twenty protons. Then its $m/z$ is small, although its mass is not.

::: example ex:msp-count-the-charges (One mass, several places)
A model substance has the mass 5,000.0 u. In the spray it takes 4, 5 or 6 protons (1.0073 u each). Where are its peaks?

With four protons it is $(5000.0 + 4 \times 1.0073)/4 = 1251.0$. With five it is 1001.0, and with six it is 834.3.

How can you count the charges, if you do not know the mass? Look at the isotopes. A molecule with one ¹³C is 1.003 u heavier. With five charges this is 0.20 on the axis. So a step of 0.20 says "five charges".
:::

## A bottle of vapour in every minute {#sec:msp-pumps}

The spray stands in the air of the room. The analyser stands in a vacuum. Between them is a door that has to be open.

::: example ex:msp-water-becomes-vapour (One small stream of water)
A liquid chromatograph sends 0.2 mL of water into the spray in each minute. How much vapour is this at 25 °C and normal pressure?

0.2 mL of water is 0.2 g, or $0.2/18.0 = 0.0111$ mol. One mole of a gas takes 24.5 L here. So the stream becomes $0.0111 \times 24.5 = 0.272$ L of vapour, 272 mL in each minute.
:::

::: figure fig:msp-drop-becomes-a-cloud {fig=a3-10-drop-becomes-a-cloud width=1}
One drop of water beside the vapour that it becomes at 25 °C and normal pressure. The volumes are drawn to scale, 1 to 1,360.
:::

No pump could bring all this into the vacuum and still keep the vacuum.

::: example ex:msp-pump (How strong is the pump?)
Only 1 mL of gas (measured at normal pressure) comes through the door in each minute. A pump has to hold the pressure at $10^{-3}$ Pa. How many litres must it take in one second?

The amount of a gas goes with $pV$. In one second there comes in $\qty{101325}{Pa} \times \qty{1e-6}{m^3}/60 = \qty{1.69e-3}{Pa.m^3}$. At $10^{-3}$ Pa this fills 1.69 m³. So the pump must take 1,700 L in each second.

With all of the 272 mL it would be 460,000 L in each second, the air of a large hall. So most of the vapour must stay outside.
:::

What do you do when one pump is not enough? You take several, one behind the other. The door is a hole as fine as a needle. Behind it lies a first small room, and a strong simple pump takes away nearly all the gas. The ions are guided by fields to the next hole. There is a second room, a second pump, and so on. The pressure falls from room to room, and the ions go on.

::: figure fig:msp-three-pumps-in-a-row {fig=a3-10-three-pumps-in-a-row width=1}
From the air of the room to the analyser. The pressures are chosen by us as round numbers, and each instrument has its own. The way under each room is the mean way there.
:::

You see here where this instrument is weak. The needle, the spray and the first hole are the parts that the sample touches. Salt from a sample stays there as a crust. The analyser behind them stays clean for years. If the signal gets smaller from day to day, look at the door first.

**Which box?** A mass spectrometer shows a small peak at 18 and one at 28, with no sample at all. What is it? The masses are those of water and nitrogen. The room is never empty: water comes off its walls for days, and air comes through each small leak. A person who knows the instrument looks at these two lines every morning. If 28 and 32 have grown together, there is a leak, and it is not in the sample.
