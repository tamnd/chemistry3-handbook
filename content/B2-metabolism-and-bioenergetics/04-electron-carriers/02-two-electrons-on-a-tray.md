---
title: Two Electrons on a Tray
---

## What leaves a fuel? {#sec:nad-what-leaves}

"Oxidation is loss of electrons." You have known this sentence for years. Now try to see it. Here is lactate, the fuel that a working muscle sends into the blood. It becomes pyruvate:

$$ \ce{CH3CH(OH)COO- -> CH3COCOO- + 2 H+ + 2 e-} . $$

Two H have left, one from the oxygen atom and one from the carbon atom. Where were the two electrons? They were the *bond* between carbon and its H. If a bare H⁺ left the carbon atom, the pair would stay behind, and nothing would be oxidized. So the H of the carbon atom must take the pair with it. An H with two electrons has its own name. It is a *hydride*, $\ce{H-}$: a proton and a pair (@def:hyd-hydride).

The other H leaves the oxygen atom without electrons, as an H⁺. The two H of this reaction look the same on paper, and they are as different as a full purse and an empty one (@fig:nad-what-moves).

::: figure fig:nad-what-moves {fig=b2-04-what-moves width=1}
Lactate gives two electrons to NAD⁺. The blue pair is the old C−H bond. It moves to the ring together with its proton, as a hydride. The H of the OH goes to a nitrogen atom of the enzyme and from there into the water. R is the rest of the carrier.
:::

Does a hydride swim through the cell? No! A free $\ce{H-}$ would tear an H⁺ from the nearest water and leave as hydrogen gas. In the enzyme it never gets free. It is handed from one carbon atom straight to another one, over a gap of about three ångströms. (O2 showed the same hand-over with other molecules, @fig:gri-hydride-pair.)

## The ring that takes it {#sec:nad-ring-that-takes}

The taker is *NAD⁺*, nicotinamide adenine dinucleotide. The long name is a parts list: two nucleotides, hung together at their phosphates. One of them has adenine as its base. The other one has nicotinamide, a ring of five carbon atoms and one nitrogen atom, and this ring does all the work. The rest is a handle by which enzymes hold it.

::: definition def:nad-electron-carrier (Electron carrier) {lean="none: a definition, with nothing to prove"}
An **electron carrier** is a molecule that takes electrons from one substance and gives them to another one, and comes out as it went in. **NADH** is the full form of the carrier NAD⁺: it has one hydride more.
:::

In @fig:nad-ring you see what changes. The hydride lands on the carbon atom opposite the nitrogen atom. This place had one H, and now it has two. The nitrogen atom had a positive charge, and the arriving pair has paid it off. All other atoms stay where they were.

::: figure fig:nad-ring {fig=b2-04-nad-ring width=1}
The working ring, empty and full. Only the carbon atom at the top and the charge at the nitrogen atom change. R is the handle, which is the same on both sides.
:::

Why does the ring take a hydride, and why does it give it back? NAD⁺ is short of electrons, because of its positive nitrogen atom, so it accepts. But it pays a price. As NAD⁺ the ring is aromatic, like benzene, and as NADH it is not. A ring that can become aromatic again by giving something away is a good giver. It is a carrier because *both* directions are possible.

So the full equation of the carrier is

$$ \ce{NAD+ + H+ + 2 e- <=> NADH}, \qquad E^{\circ\prime} = \qty{-0.320}{V} . $$ {#eq:nad-half-reaction}

And with lactate it is

$$ \text{lactate} + \ce{NAD+} \rightleftharpoons \text{pyruvate} + \ce{NADH} + \ce{H+} . $$ {#eq:nad-lactate}

Count for yourself. Two H left the lactate. *One* of them is on the carrier now, and the other one is an H⁺ in the water. *Two* electrons left the lactate, and *both* are on the carrier. Whoever writes "NAD⁺ + 2 H" loses sight of the thing that the chapter is about.

::: remark rem:nad-how-we-know (How does one know that the hydride goes straight across?)
One marks it. Take a fuel in which the H of the carbon atom is deuterium, and let the enzyme work in ordinary water. The deuterium turns up on the ring of the carrier [@wikipedianad2026]. If the hydrogen had gone through the water, it would be lost among a crowd of ordinary H. There is a second surprise. The ring has two faces, and an enzyme always uses the same one. Some enzymes put the hydride on one face and others on the other [@wikipedianad2026].
:::

::: figure fig:nad-pocket {fig=b2-04-pocket width=1 interactive=nad-in-its-pocket}
NADH in human lactate dehydrogenase, measured with X-rays. The grey line is the chain of one of the parts of the enzyme, with 331 amino acids. Data: Protein Data Bank, 1I10 [@read2001ldh].
:::

The long handle lies stretched out in a groove, almost 2 nm from end to end. Only the working ring is in the pocket with the fuel. In this crystal a molecule that resembles pyruvate sits in the place of the fuel, and it does not react. That is why anybody could take the picture. We measured in the coordinates: from the carbon atom that gives the hydride to the carbon atom that would take it there are 3.3 Å. Around them stand a histidine that hands over the proton, and two arginines that hold the guest by its oxygen atoms.

## A light that goes out {#sec:nad-light}

An electron has no colour. How do you see it leave?

The ring helps. NAD⁺ and NADH both take up ultraviolet light at 260 nm, because of the adenine. But only NADH has a second band, with its top at 340 nm [@wikipedianad2026; @blacker2016]. The eye sees nothing of this, and an instrument sees it well.

::: figure fig:nad-light-340 {fig=b2-04-light-at-340 width=1}
The band of NADH at 340 nm. NAD⁺ takes up nothing here. A model curve, drawn from three measured numbers: the top at 340 nm, the width of 60 nm at half height [@blacker2016], and the coefficient of 6220 L/(mol cm) [@wikipedianad2026].
:::

::: example ex:nad-light (How much is 0.62?)
A clear box, 1 cm wide, holds NADH with 0.10 mmol/L. What does the instrument read at 340 nm?

*Solution.* By @law:bee-beer-lambert,
$$ A = \varepsilon c l = 6220 \times \qty{1.0}{} \times 10^{-4} \times 1 = \qty{0.62}{} . $$

*Check.* An absorbance of 0.62 lets a quarter of the light through, $10^{-0.62} = 0.24$. This is a comfortable range for an instrument. If the line now falls to 0.31, half of the NADH has become NAD⁺, and half of the electrons are gone.
:::

This is one of the most used tricks of biochemistry. Whatever an enzyme does, if NADH appears or disappears, you get a line on a screen. And if it does not, one looks for a second enzyme that uses the product and needs NADH. It is done in an instrument with a closed lid, for light at 340 nm harms the eyes. In this book you read about it, and you do not build it.

::: figure fig:nad-follow {fig=b2-04-follow-the-line width=1}
Pyruvate and a little lactate dehydrogenase are added to 0.10 mmol/L NADH. Left, what the instrument shows. Right, the amount that has reacted, from the same line. A model, not a measurement.
:::

## Does the ladder tell the truth? {#sec:nad-truth}

The potentials come from one kind of measurement, and light is another one. So let one test the other. Mix lactate and NAD⁺, add the enzyme, wait until the line is flat, and read how much NADH there is. This gives the equilibrium constant without a single volt.

::: example ex:nad-lactate (Two ways to one constant)
What equilibrium constant does the ladder give for pyruvate and NADH at 37 °C, and does it agree with a measured one?

*Solution.* The step from −0.32 V to −0.19 V is 0.13 V, and
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times \qty{0.13}{} = \qty{-25.1}{kJ/mol}. $$
With $RT$ = 2.579 kJ/mol at 37 °C,

<!-- chb:allow N007 the potentials are printed in the line before, from the data set of the ladder -->
$$ K' = \frac{[\text{lactate}][\text{NAD}^+]}{[\text{pyruvate}][\text{NADH}]} = e^{\qty{25.1}{}/\qty{2.579}{}} = \qty{1.7}{} \times 10^{4}. $$

*Check.* A measured value for the opposite direction, at pH 7.2, is $1.85 \times 10^{-4}$ [@wilson2021homeostasis]. That reaction makes an H⁺. At pH 7.0 there is $10^{0.2} = 1.58$ times more H⁺, so there the constant is smaller, $1.17 \times 10^{-4}$. Turned around, this is $8.6 \times 10^{3}$. As a step on the ladder it is 0.121 V, and the ladder said 0.13 V. They differ by 0.009 V. The table has only two digits after the point, so more agreement would be luck.
:::

A factor of two in $K'$ and a difference of 0.01 V are the same thing here. This is worth remembering. A small error in a potential becomes a large one in a constant, because the constant has the potential in its exponent.

Now a surprise. The balance lies far on the side of lactate. Does a cell turn all its pyruvate into lactate, then? Put real numbers in. In the cytosol there is about 1000 times more NAD⁺ than NADH [@borst2020]. Then $[\text{lactate}]/[\text{pyruvate}] = 1.7 \times 10^{4}/1000 = 17$. A cell that keeps its carrier empty makes the balance milder by a factor of 1000. The share of full trays decides, and @sec:nad-two-jobs comes back to it.

## How many trays for a sugar? {#sec:nad-how-many}

::: example ex:nad-glucose-count (The electrons of glucose)
How many electrons does glucose give when it burns to $\ce{CO2}$, and how many NAD⁺ can they fill?

*Solution.* In $\ce{C6H12O6}$ the hydrogen atoms count $12 \times (+1)$ and the oxygen atoms $6 \times (-2)$. The sum is zero, so the six carbon atoms have 0 on average. In $\ce{CO2}$ each has +4. So
$$ 6 \times 4 = 24 $$
electrons leave, and at two for each tray that makes 12 trays.

*Check.* From the other side: burning needs 6 $\ce{O2}$, and each takes four electrons, which is 24. In the real cell two of the twelve trays are flavins (@sec:nad-flavin), and ten are NADH. Chapters 5 and 7 will fill them one by one.
:::

The number of trays in a cell is small. The number of electrons in a day is not. The person of Chapter 1 uses 21.7 mol of $\ce{O2}$ in a day. This is 87 mol of electrons, or 43 mol of full trays. Nobody owns 43 mol of NAD⁺. That much would weigh 29 kg. So each tray must be emptied and filled again, all day long. A carrier is no fuel. It is a bucket in a chain of buckets.

::: check chk:nad-count-electrons
@fig:nad-check-count shows three reactions with a gap each.

1. Fill the gaps: how many NAD⁺ are needed?
2. In the second reaction ethanol and water lose five H. Where are they in the end?
3. Fumarate becomes succinate. Does this fill a tray or empty one?
:::

::: figure fig:nad-check-count {fig=b2-04-check-count-electrons width=1}
For @chk:nad-count-electrons. In lines 1 and 2 the sign ? stands for how many carriers there are. In line 3 it stands for a full tray or an empty one.
:::
