---
title: Iodomethane Comes in Another Way
---

## From behind {#sec:oxa-behind}

Now the second partner, $\ce{CH3-I}$. The count does the same as before: plus two, plus two, plus two. It is tempting to draw the same triangle again, with carbon and iodine in place of the two hydrogen atoms, and to turn the page.

But look at the molecule. Hydrogen has two equal ends. Iodomethane has not. Its carbon has three hydrogen atoms round it like an umbrella, and on the fourth side sits a big iodine atom that can live as an ion of its own. You have met this molecule before. A partner with a pair comes to the carbon atom from the side opposite to iodine, and iodide leaves with the pair of the old bond (@sec:sub-from-behind). The partner was called a nucleophile there, and iodide is the leaving group (@def:sub-nucleophile, @def:sub-leaving-group).

Does the metal have such a pair? Yes. A flat square with eight d electrons has a full cloud that stands up out of the plane. So the metal can do what a hydroxide ion does.

::: figure fig:oxa-behind {fig=i3-07-attack-from-behind width=1 interactive=iodomethane-from-behind}
Iodomethane and the ion $\ce{[Rh(CO)2I2]^-}$. First rhodium, carbon and iodine stand in one line. Then methyl has a bond to rhodium, and iodide is free. At the end iodide takes the empty place on the other side. The places are drawn as the model foretells them. The station in the middle belongs to the model.
:::

The step now has two halves.

1. *The metal gives its pair to carbon, and iodide leaves.* After this half the complex has five neighbours. Count it with neutral pieces. Rhodium brings 9, two carbon monoxide 4, two iodine 2 and methyl 1. The minus charge has left with the iodide. So the total is $9 + 4 + 2 + 1 = 16$, as before. That is no wonder: the pair of the new bond was the metal's own.
2. *Iodide comes back and sits down.* It brings a pair, and the total is 18.

The two ends of the molecule part in the first half and meet the metal one after the other. So nothing forces them to end side by side. The empty place after the first half lies opposite methyl, and that is where iodide will arrive first. This answers the second question of your prediction. If you wrote "opposite", you were right for the drawing, and the drawing is what this path foretells. In a real flask a complex with five neighbours can also change its shape before iodide comes. So "opposite" is a good sign for this path, and "side by side" is no proof against it.

## Four things to measure {#sec:oxa-four-tests}

A path of this kind can be tested. Nobody can watch it, but it leaves marks.

*First, the rate law.* If the slow half needs one metal complex and one iodomethane, the rate has to double when either of the two is doubled.

::: law law:oxa-rate-of-two (Two partners meet) {evidence=lab:oxa-does-not-fit lean="none: a rate law that was found by experiment"}
For iodomethane, or another partner RX that comes by such a path, the rate is
$$
\text{rate} = k\,[\mathrm{M}]\,[\mathrm{RX}].
$$
:::

How does one see that? One takes much more iodomethane than metal. Then its concentration hardly changes while the metal is used up, and $k\,[\mathrm{RX}]$ is a constant. Call it $k_\mathrm{obs}$, the observed constant. The metal complex now disappears like a radioactive element, with one half-life after the other (@law:fad-half-lives). Repeat it with other amounts of iodomethane, and draw $k_\mathrm{obs}$ against $[\mathrm{RX}]$. The forecast is a straight line through zero.

::: figure fig:oxa-line {fig=i3-07-rate-against-iodomethane width=1}
The observed constant at 25 °C. The points belong to a rhodium complex with a special neighbour, dppms, that holds with a phosphorus and a sulfur atom. We read them by eye from the picture of a poster [@haynesectoc3]. The line through zero is ours. The dashed line belongs to the ion with two carbon monoxide and is drawn with its measured constant [@ivko2022].
:::

The points lie on the line. A straight line through zero says that the reaction is first order in iodomethane, and that no other way is open that works without it. Keep this figure in mind for the lab in Section 7. There you will compare its slope with a number that was printed beside it.

*Second, the hand of the carbon.* Iodomethane has three equal hydrogen atoms, and nobody can see whether they have turned over. On a carbon atom with three *different* neighbours one can.

::: figure fig:oxa-hand {fig=i3-07-hand-turns-over width=1}
A carbon atom with a hand of its own, and the two results. The numbers are from a complex of palladium(0) and one allylic chloride (a chloride beside a double bond) in two solvents [@echavarrenhoms2013]. They were measured on the end product, and later steps keep the hand.
:::

An attack from behind turns the three neighbours over, the Walden inversion (@def:sub-walden-inversion). A triangle comes from the front and leaves the hand as it was. For palladium with four phosphines and halides of this kind the usual result is that the hand turns over [@espinetechavarren2004].

The two lines of numbers in @fig:oxa-hand are more than a confirmation. With one and the same chloride the hand turned over in *all* molecules in acetonitrile, a solvent with a strong dipole. In benzene 96 of 100 kept it [@echavarrenhoms2013]. So one partner went two ways, and the solvent chose. A solvent that holds ions well makes the path with a free halide cheap. In benzene an ion is lonely, and the triangle wins.

*Third, the disorder that is lost.* At the top of the hill rhodium, carbon and iodine have to stand in one line. That is a strict order for two molecules that have been tumbling about freely. So the entropy of activation should be strongly negative.

It is. For $\ce{[Rh(CO)2I2]^-}$ with iodomethane the poster gives $\Delta H^\ddagger = 50$ kJ/mol and $\Delta S^\ddagger = -165$ J/(mol K), with errors of 1 and 4 [@haynesectoc3]. For hydrogen the entropy was −53.

::: example ex:oxa-share-of-the-entropy (How much of the hill is order?)
*Question.* Which share of the barrier $\Delta G^\ddagger$ comes from the entropy at 25 °C, and which at 185 °C, where factories work?

*At 25 °C.* $-T\Delta S^\ddagger = 298.15 \times 0.165 = 49.2$ kJ/mol. The barrier is $50 + 49.2 = 99.2$ kJ/mol. The share is $49.2/99.2 = 0.50$, one half.

*At 185 °C.* $-T\Delta S^\ddagger = 458.15 \times 0.165 = 75.6$ kJ/mol. The barrier is $125.6$ kJ/mol, and the share is $75.6/125.6 = 0.60$.

*For hydrogen on the iridium complex at 25 °C.* $298.15 \times 0.053 = 15.8$ kJ/mol. The barrier is $57.8$ kJ/mol, and the share is $0.27$.

*Check.* The part with the entropy grows with $T$, and the ratio $75.6/49.2$ is $1.54$, the same as $458.15/298.15$.

*What it means.* The hill gets *higher* when you heat, and still the reaction gets faster, because the thermal energy grows faster than the hill. Half of the trouble of this reaction is not a strong bond. It is standing in line.
:::

::: figure fig:oxa-parts {fig=i3-07-disorder-that-is-lost width=1}
Three barriers, cut into two parts each. The values for hydrogen are for the iridium complex with iodide [@procacci2016], the others for $\ce{[Rh(CO)2I2]^-}$ [@haynesectoc3]. The percentage is the share of the entropy.
:::

*Fourth, the solvent.* In the first half a charge is set free. A solvent with a dipole should make this easier. You have seen one example above, where the solvent changed even the path. It is the weakest of the four tests, because a solvent does many things at a time. It can sit down on the metal, for instance.

The authors of the poster say it with care. The order of the reaction and the large negative entropy "are consistent with" an attack of the metal on carbon [@haynesectoc3]. That is the right word. For this complex they measured two of our four marks, and both fit the path. The other two come from relatives. A mechanism is a model that has not failed yet.

## What the numbers mean for one rhodium {#sec:oxa-one-rhodium}

::: example ex:oxa-how-long-one-rhodium-waits (How long one rhodium waits)
*Question.* The solution has 1 mol/L iodomethane. How long does it take until half of the $\ce{[Rh(CO)2I2]^-}$ has reacted, at 25 °C and at 185 °C?

*The constant.* By @law:pas-eyring, $k = \dfrac{k_\mathrm{B}T}{h}\,e^{\Delta S^\ddagger/R}\,e^{-\Delta H^\ddagger/RT}$. At 298.15 K the first factor is $6.21 \times 10^{12}$ per second, the second $2.41 \times 10^{-9}$ and the third $1.74 \times 10^{-9}$. Together $k = 2.6 \times 10^{-5}$ L/(mol s). At 458.15 K the same way gives $k = 0.046$ L/(mol s).

*The half-life.* With $k_\mathrm{obs} = k \times 1$ mol/L it is $\ln 2/k_\mathrm{obs}$. At 25 °C that is $0.693/(2.6 \times 10^{-5}) = 2.7 \times 10^4$ s, about 7.4 hours. At 185 °C it is $0.693/0.046 = 15$ s.

*Check.* A constant for the same ion was measured in other laboratories too. With four different positive ions beside it the values at 25 °C lie between 2.7 and $5.8 \times 10^{-5}$ L/(mol s) [@ivko2022]. Our number sits at the lower end.

*What we have to trust.* The barrier was measured between 10 and 35 °C. The number for 185 °C lies far outside. If $\Delta S^\ddagger$ is wrong by 4 J/(mol K), the constant is wrong by a factor of 1.6.
:::

7.4 hours is a long time for a factory, and 15 seconds is a good time. This one step is the slowest of the whole wheel that makes acetic acid from methanol, more than five million tonnes in a year when the poster was written [@haynesectoc3]. Chapter 11 follows that wheel. Here we need only its first tooth.

And now a chemist's question: could the metal be made to attack better? It needs more electrons. Give it a neighbour that gives.

::: figure fig:oxa-two-lines {fig=i3-07-eyring-line-of-two width=1}
Two complexes, two lines. The full parts lie in the range of the measurements, 10 to 35 °C, and the dashed parts are carried on with the same two numbers [@haynesectoc3]. The scale goes in powers of ten.
:::

::: example ex:oxa-richer-metal (Nine kilojoules)
*Question.* In $\ce{[RhI(CO)(\text{dppms})]}$ the neighbour dppms gives electrons to the metal. The barrier there is $\Delta H^\ddagger = 41$ kJ/mol and $\Delta S^\ddagger = -166$ J/(mol K) [@haynesectoc3]. How much faster is it?

*The easy way.* The entropies are nearly the same, so only the 9 kJ/mol count:
$$
\frac{k_2}{k_1} \approx e^{9000/(8.314 \times 298.15)} = e^{3.63} = 38.
$$
With the small difference in the entropy it is a factor of 33 at 25 °C.

*At 185 °C.* $e^{9000/(8.314 \times 458.15)} = e^{2.36} = 10.6$, and with the entropy 9.4.

*Check.* In @fig:oxa-two-lines the lines come closer to each other when it gets hotter. A difference in $\Delta H^\ddagger$ counts less when there is more thermal energy to pay with.

*Compare.* The authors say "ca. 10x" for 185 °C. In the reactor they found the new complex six to nine times as fast [@haynesectoc3]. A line carried on over 150 degrees came out nearly right. That is good luck as well as good work.
:::

A small warning about words. "The metal attacks" is a picture. The metal has no aim. A full cloud of high energy meets an empty cloud of low energy, and the closer the two lie, the lower the hill. "Richer in electrons" means that the full cloud lies higher.

## A third way, with single electrons {#sec:oxa-third}

There are partners for which neither the triangle nor the attack from behind fits. Bromobenzene is one. Its carbon sits in a flat ring, and the side opposite to bromine is *inside* the ring, where no metal gets in.

::: figure fig:oxa-third {fig=i3-07-third-path-single-electrons width=1}
A wheel with radicals. Ph• is a phenyl group with a single electron. It meets platinum(0), and the new complex has a single electron too. That one takes bromine out of bromobenzene. The product is ready, and a new Ph• is free for the next turn [@wikipediaoxidativeaddition2025].
:::

This path was proposed for platinum with two phosphines and bromobenzene, when something starts the first radical. The page that we follow adds a warning: some details of the radical paths remain under dispute [@wikipediaoxidativeaddition2025].

Follow the electrons round @fig:oxa-third. The oxidation number of platinum goes up by one in the first half and by one more in the second. So the metal gives its two electrons one at a time.

How would you see it? By three marks.

- *The hand is lost.* A free radical lives long enough to turn round, and the metal can take it from either side. From one hand comes a mixture of both.
- *A trace stops it.* The wheel goes round many times for each radical that was made at the start. Something that catches radicals takes the wheel away, and a small amount is enough.
- *The rate is hard to repeat.* It depends on how many first radicals there are, and light or a trace of oxygen can change that number.

::: figure fig:oxa-three-ways {fig=i3-07-three-ways-in width=1}
Three ways for one name. The entries tell what is usual. A single row never decides, and two or three together do so fairly well.
:::

So "oxidative addition" is the name of a *result*: plus two, plus two, plus two. It says nothing about the way. When you read the name in a paper, ask at once which of the three ways is meant and how the authors know.

One more thing falls out of the table. A complex with 18 electrons has no empty place, and the triangle is closed for it. But the first half of the attack from behind asks only for a pair, and many complexes with 18 have one. So such a complex can take the methyl group of iodomethane without losing a neighbour first. It ends as a positive ion, and iodide stays outside.

::: figure fig:oxa-check-way {fig=i3-07-check-which-way-in width=1}
For @chk:oxa-which-way. Three additions of a halide RX to three metals, in made-up numbers.
:::

::: check chk:oxa-which-way
Look at the three cases in @fig:oxa-check-way.

1. Which way in does each case suggest?
2. Which column would you trust least, and why?
3. For case A somebody finds later that the ends stand side by side after a day. Do you have to change your answer?
4. Which one of the three would you expect to have the most negative entropy of activation?
:::
