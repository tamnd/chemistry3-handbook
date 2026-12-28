---
title: A flat world
---

Molecules in a layer can run in two directions and not in the third. They live in a world without height. What would a gas be there, and a liquid, and a solid? You know the three from a room. Here they are again on a plane, and you can tell them apart with one number, the area for each molecule.

## A gas without height {#sec:lyr-a-gas-without-height}

Put a few molecules of fat on a whole tray of water. Each has a head that stays in the water, so it does not fly off and does not sink. It drifts. It meets another one only now and then. Such a crowd fills any area that you give it, and it pushes at the wall. That is what a gas does.

::: figure fig:lyr-flat-gas {fig=p8-04-flat-gas width=0.95}
A flat gas from above. Each molecule has 10 nm² for itself, about fifty times the area that it stands on. The square is 14 nm wide. Drawn with random places.
:::

::: theorem thm:lyr-flat-gas (The law of the flat gas) {lean="none: a limiting law for molecules that do not attract each other"}
Molecules on a liquid that are so far apart that they do not feel each other have the film pressure
$$ \Pi_\mathrm{f} = \frac{kT}{a}, \qquad\text{or}\qquad \Pi_\mathrm{f}A = nRT, $$ {#eq:lyr-flat-gas}
where $a$ is the area for each molecule and $n$ is the amount of the molecules on the area $A$.
:::

::: proof
Let $N$ molecules drift on the area $A$. The temperature is constant. None of them feels another, so the energy of the layer does not depend on the area. The entropy does. Each molecule has a number of places that is proportional to $A$. When the area grows from $A$ to $A+\mathrm{d}A$, the entropy of each molecule grows by $k\,\mathrm{d}A/A$, and that of all of them by $Nk\,\mathrm{d}A/A$. So the free energy changes by
$$ \mathrm{d}F = -T\,\mathrm{d}S = -\frac{NkT}{A}\,\mathrm{d}A. $$
The layer can do the work $\Pi_\mathrm{f}\,\mathrm{d}A$ on the wall while it grows, and this work is $-\mathrm{d}F$. So $\Pi_\mathrm{f} = NkT/A = kT/a$.
:::

Compare this with $pV=nRT$. The area has taken the place of the volume, and nothing else has changed. The kind of the molecule does not appear. A fat, a protein and a soap push equally hard, molecule for molecule, as long as they are far apart.

::: example ex:lyr-flat-gas (How hard does a flat gas push?)
Each molecule has 10 nm² at 25 °C. How large is the film pressure? And with 100 nm²?

*Compute.* $\Pi_\mathrm{f} = \dfrac{\qty{4.12e-21}{J}}{\qty{10e-18}{m^2}} = \qty{4.1e-4}{N/m} = \qty{0.41}{mN/m}$. With ten times the area it is 0.041 mN/m.

*Look back.* Water has 72 mN/m. The flat gas changes it by half a percent, or by half a thousandth. No disc on a kitchen balance would show it. That is why Pockels called such a surface normal.
:::

Push such a gas together, and it should follow the law up to small areas. Palmitic acid at 16 °C should have $\qty{3.99e-21}{J}/\qty{0.23}{nm^2} = \qty{17}{mN/m}$ when each molecule has 0.23 nm². Langmuir found less than 0.2 [@langmuir1917]. The gas law fails by a factor of nearly one hundred. The molecules are not independent at all. They hold on to each other, side by side, with their long tails.

## Three states {#sec:lyr-three-states}

So the layer does what steam does in a cold room. It condenses. Some of the molecules gather in flat islands, and between the islands a thin gas is left.

::: figure fig:lyr-three-states-flat {fig=p8-04-three-states-flat width=1}
Three states of a layer, from above. Left: a gas with an island in it. Middle: a liquid, crowded and without order. Right: a solid, with each molecule in its place. A green circle is a head with its tail above it.
:::

While islands and gas are there together, the wall does not feel much. Push, and more gas joins the islands. The pressure stays the same, just as the pressure of steam over water stays the same when you push the piston. For palmitic acid at 16 °C this constant pressure is below 0.1 mN/m. The gas between the islands then has more than 40 nm² for each molecule. This is why the curve in @fig:lyr-push-the-barrier lies on zero for such a long way. When the last gap closes, the wall meets the islands themselves.

What are the islands, liquid or solid? The slope tells. At 16 °C the curve is so steep that chains must stand next to chains like pencils in a box. Langmuir called this layer a solid. At 45 °C the push begins at 0.33 nm² and grows slowly. The chains move there, they swing and bend, and each of them needs more room. This is a flat liquid. It is not a gas: at 0.33 nm² the flat gas would push with 13 mN/m, and the measured value is 1.

::: pitfall pit:lyr-area-too-small (An area that cannot be true)
Follow the curve of 45 °C to the left. It goes on to 0.10 nm² and even to 0.02. No chain can stand on so little. The number on the axis is the area divided by *all molecules that were put on the water*. Here many of them were no longer in the layer. The paper does not show where they had gone. So trust the right part of this curve, and take the left part as a sign that the layer was leaking.
:::

## One area for all {#sec:lyr-one-area-for-all}

Now to the page that you kept. Langmuir put nine fats and waxes on his tray. For each of them he found the area at which the layer is closed. He divided the volume of a molecule by it and got its height.

::: figure fig:lyr-chain-of-one-area {fig=p8-04-chain-of-one-area width=1}
Table I of Langmuir's paper as a picture [@langmuir1917]. Left: the area for each *chain*. Right: the height of the layer. The three straight acids and the straight fat stand on almost the same area, but their heights differ. The three with a double bond in each chain need twice as much.
:::

| Molecule | Carbon atoms in one chain | Area, nm² | Area for each chain, nm² | Height, nm |
| --- | --- | --- | --- | --- |
| palmitic acid | 16 | 0.21 | 0.21 | 2.40 |
| stearic acid | 18 | 0.22 | 0.22 | 2.50 |
| cerotic acid | 26 | 0.25 | 0.25 | 3.10 |
| tristearin, a fat | 18, three times | 0.66 | 0.22 | 2.50 |
| oleic acid | 18, one double bond | 0.46 | 0.46 | 1.12 |
| triolein, an oil | 18, three times, one double bond each | 1.26 | 0.42 | 1.30 |

From the first acid to the third the chain grows by ten carbon atoms, more than the half. The area grows by a fifth. So answer C is the best one, though "almost equally wide" hides a small rest. What does this say about the molecules? If they lay flat on the water, the longer one would need more water. It does not. *They stand.* The water sees only their heads, and the heads are the same.

::: figure fig:lyr-stand-or-lie {fig=p8-04-stand-or-lie width=0.95}
The same molecule of stearic acid two times, to scale. Lying it covers about 1.1 nm² of water. Standing it covers a fifth of that. The measured area is 0.22 nm².
:::

There is a second test, and it uses nothing from the tray. In E1 the tail of a soap with twelve carbon atoms had a volume of 0.350 nm³ and, when stretched, a length of 1.67 nm. Divide them: $0.350/1.67 = \qty{0.21}{nm^2}$. This is how thick a stretched chain is. The layer on the tray has the same number. So the chains stand, they are stretched, and there is no room left between them.

And the fat with three chains stands on three times the area. It has let all its three tails point up. The head is one, but the tails set the price of the ground.

::: example ex:lyr-stearic (How much is a layer?)
Stearic acid has 284.5 g/mol and a density of 0.94 g/cm³. In a closely pushed layer each molecule has 0.20 nm². What is the mass of one square metre of this layer, and how high is it?

*Count.* $\dfrac{\qty{1}{m^2}}{\qty{0.20e-18}{m^2}} = 5.0\times10^{18}$ molecules, or 8.3 µmol.

*Mass.* $\qty{8.3e-6}{mol}\times\qty{284.5}{g/mol} = \qty{2.4e-3}{g} = \qty{2.4}{mg}$.

*Height.* One molecule has the volume $\dfrac{284.5}{0.94\times6.02\times10^{23}}\,\text{cm}^3 = \qty{0.50}{nm^3}$. On 0.20 nm² it is $0.50/0.20 = \qty{2.5}{nm}$ high.

*Look back.* A sheet of paper of this size has 80 g. The layer has a tenth of the mass of a grain of rice. And it is as high as a stretched molecule is long, 2.3 nm, plus its head.
:::

## A kink needs room {#sec:lyr-a-kink-needs-room}

Stearic and oleic acid have the same number of carbon atoms. They differ in one double bond in the middle of the chain. Stearic acid is a white solid like candle wax, and oleic acid is an oil. On water oleic acid needs twice the area.

::: figure fig:lyr-kink-in-the-chain {fig=p8-04-kink-in-the-chain width=0.95}
Straight chains stand close. A chain with a bend keeps its neighbour away, and gaps are left. The gaps are drawn a little too regular. In a real layer the bent chains move all the time.
:::

A double bond of this kind puts a bend into the chain (@fig:lyr-kink-in-the-chain). Bent chains do not fit side by side. That is a good reason, and you will find it in each book of biology, because it also keeps the wall of a cell soft.

But look at Langmuir's table again, for it has a trap for quick readers. Trielaidin is the fat with the same double bonds in the other form, in which the chain stays straight. By the reason with the bend it should stand like tristearin on 0.66 nm². It needs 1.20, almost as much as triolein with its bends. So at the point where the push just begins, the bend is not the whole story. Langmuir had another idea: water attracts the double bond itself a little, so the chain comes down to the water with its middle. A reason that explains one line of a table is a good start. It has to explain the next line as well.

::: figure fig:lyr-check-lie {fig=p8-04-check-lie width=0.9}
A flat molecule, 0.9 nm long, 0.7 nm wide and 0.35 nm thick. It can lie on the water or stand on one of its edges.
:::

::: check chk:a-flat-world
1. The molecule in @fig:lyr-check-lie makes a closed layer with 0.31 nm² for each molecule. How does it stand?
2. A protein with 60,000 g/mol and a soap with 300 g/mol are both flat gases with 50 nm² for each molecule. Which one has the larger film pressure? How large is it at 25 °C?
3. On a tray the wall goes in slowly from 5 nm² to 1 nm² for each molecule. The film pressure stays at 0.08 mN/m all the way. What is on the water?
4. A chain gets four more carbon atoms. What happens to the area and to the height of the closed layer?
:::

All these molecules were put on the water from above, and they could not dissolve. A soap can. It is free to choose between the inside and the top. How many of its molecules sit at the top then? Nobody has put them there, so nobody has counted them.
