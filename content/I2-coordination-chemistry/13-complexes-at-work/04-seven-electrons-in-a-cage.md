---
title: Seven Electrons in a Cage
---

::: figure fig:wrk-mri {fig=i2-13-picture-with-and-without width=1}
The head of one person in the scanner, twice. Left without a contrast agent, right with one. The bright area on the right is a place where, after a stroke, the wall between blood and brain has become leaky.
:::

A scanner of this kind sees water. More exactly, it sees the hydrogen nuclei of the water, which are small magnets (@sec:spn-from-hertz). It turns them out of their rest with a radio signal and listens how they come back. Where they come back quickly the picture is bright.

In the left picture the water of the healthy brain and the water of the damaged place come back at nearly the same speed. In the right picture something helps the water on one side only. That something is a metal ion with seven single electrons, and it is in a complex.

## Why this metal? {#sec:wrk-why-gadolinium}

Gadolinium(III) is not in the d block. It has seven electrons in seven f orbitals, one in each, all with the same spin. No ion can have more than that. Its magnetic moment, by the rule of Chapter 6 (@law:spn-spin-only), is

$$\sqrt{7 \times 9} = \sqrt{63} = 7.94$$

in the usual unit. (@ex:spn-gadolinium found nearly this number from a balance.) And the f electrons sit deep inside the ion, so no ligand can pair them. Choose the ligand as you like: the seven stay single.

A water molecule that sits right on the gadolinium feels this strong magnet at once, and its hydrogen nuclei calm down much faster. For the third question of our list, the *spin*, the answer is settled before we begin.

But gadolinium(III) as a free ion does harm. It is nearly as large as calcium(II), and gets in the way wherever calcium has a job [@domingo2025]. In blood it also falls out as a solid with phosphate [@do2022]. So nobody may put the bare ion into a vein. It needs a ligand, and the ligand has a hard task.

## Eight hands and an open window {#sec:wrk-window}

::: figure fig:wrk-cage {fig=i2-13-seven-spins-and-one-water width=1 interactive=nine-neighbours-turn}
Gadolinium(III) with a ring ligand, from a measured crystal [@janicki2019]. Four nitrogens of the ring below, four oxygens of its arms above, and on top one water. The numbers are distances in picometres. Turn it, and look for the window.
:::

The ion is large and has room for nine neighbours. The ligand takes eight of the places: four nitrogens of a ring at 265 to 268 pm, and four oxygens at the ends of four arms, at 236 to 238 pm. This is what you know from Chapter 11, a ring and a claw in one.

Why not nine? Because then no water could touch the metal, and it would do nothing for the picture. The ninth place is a window. One water sits there, 246 pm away.

One water, though, is not much. A picture needs the hydrogen nuclei of *all* the water around. So the water in the window has to change, and fast.

::: figure fig:wrk-water-changes {fig=i2-13-water-comes-and-goes width=1}
One gadolinium, one window, and many molecules of water that take turns. Each one stays for 108 billionths of a second in the mean, at the temperature of the body.
:::

It was measured: at 25 °C one water stays 244 ns in the mean, and from this and the heat of the reaction one computes 108 ns at 37 °C [@oliveira2024].

::: example ex:wrk-waters-in-the-window (How many waters does one ion reach?)
*In one second,* at 37 °C:

$$\frac{1}{108 \times 10^{-9}\ \text{s}} = 9.3 \times 10^{6}$$

Nine million molecules have had their turn.

*Is this enough for all?* Suppose the solution holds 1.0 mmol of gadolinium in a litre. A litre of water is 55 mol. So for each gadolinium there are about 55,000 molecules of water. At one every 108 ns the ion needs

$$55{,}000 \times 108 \times 10^{-9}\ \text{s} = 0.006\ \text{s}$$

for as many visits as there are molecules.

*What it says.* The nuclei in a body take about a second to calm down by themselves, some a little less and some more. In this time one gadolinium has called on its whole share of the water many times over. That is how a thousandth of a mole changes a litre.
:::

## Two hands on the metal {#sec:wrk-free-gadolinium}

Now the ligand has to do two things at once. The window changes its guest nine million times in a second. The other eight places must not open at all.

First the constant.

::: derivation der:wrk-free-metal-from-k (Free metal from the constant) {lean="none: a square root for small shares, and the condition is said in words"}
A complex ML is dissolved in water, and nothing else is there that takes M or L. The amount is $c$. A small part $x$ falls apart, and gives as much free M as free L:

$$K = \frac{[\text{ML}]}{[\text{M}][\text{L}]} = \frac{c - x}{x \cdot x}$$

If $K$ is large, $x$ is tiny beside $c$, so $c - x$ is practically $c$:

$$x = \sqrt{\frac{c}{K}}$$

Look at the root. A constant that is a million times larger makes the free metal only a thousand times less.
:::

::: example ex:wrk-free-gadolinium (Three cages)
Three real complexes have $\log K$ = 24.7, 22.46 and 16.85 at 25 °C [@do2022]. Each is dissolved with 1.0 mmol/L.

$$x = \sqrt{\frac{1.0 \times 10^{-3}}{10^{24.7}}} = 1.4 \times 10^{-14}\ \text{mol/L}$$

In the same way 1.9 × 10⁻¹³ mol/L for the second and 1.2 × 10⁻¹⁰ mol/L for the third.

*In plain words.* For the first one this is eight and a half million free ions in one millilitre, among six hundred thousand million million that are bound.

*What is not in it.* Blood is not water. H⁺ takes the ligand. Calcium, zinc and copper want it as well, and phosphate wants the metal. All of them make the free part larger. So these numbers are the least that one has to expect, and only their order means something. The constants were also measured at slightly different ionic strengths.
:::

::: figure fig:wrk-free-from-k {fig=i2-13-free-metal-from-k width=1}
Free gadolinium at 1.0 mmol/L, against $\log K$. The line falls by one power of ten for *two* units of $\log K$. The three points are the three cages of the example.
:::

After this example the first complex looks best and the second is not far behind. Would you now choose the second?

## A strong one that lets go {#sec:wrk-strong-and-slow}

Ask for the clock as well.

The second complex, with $\log K = 22.46$, has a ligand that is a *chain*. In strong acid with some zinc and copper in it, it loses its gadolinium with a half-life of 7.9 thousandths of a second. There is another complex with a slightly *smaller* constant, 21.8. Its ligand is a *ring*. At pH 5.3 its half-life is 65 years [@do2022].

::: figure fig:wrk-map {fig=i2-13-strong-and-slow-map width=1}
Seven complexes of gadolinium on the map of Chapter 12. To the right is stronger, up is slower. Open ligands (C, chain) and closed ones (R, ring) have nearly the same constants. The times differ by many powers of ten. But the chains were measured in acid of pH 1 and the rings at pH 5.3.
:::

Be careful: this comparison is not fair. The acids are not the same, and more acid means faster. Can we make it fair? For the ring with $\log K$ = 24.7 there are three measurements: 37 years at pH 5.3 (at 37 °C), 85 days at pH 2, and about 25 hours in acid of 1 mol/L, which is pH 0 [@do2022]. From pH 2 to pH 0 there is a hundred times more H⁺, and the time falls to 1/82. So it goes roughly with the acid, and at pH 1 we may expect about 8.5 days. Set this against the chain in its acid of pH 1:

$$\frac{8.5\ \text{days}}{7.9\ \text{ms}} = \frac{7.3 \times 10^{5}\ \text{s}}{7.9 \times 10^{-3}\ \text{s}} \approx 10^{8}$$

A hundred million times slower. In $\log K$ the two are two units apart, so for every 100 of the one there is 1 of the other. In time there are eight powers of ten between them.

Why does a ring hold so long? A chain can let go like a zip: one end comes loose, then the next hand, and zinc or an H⁺ sits down on the free hand before it comes back. A ring has no end. Its hands stand ready round the hole, and no single one can swing away. To lose the metal, several bonds have to go nearly together.

::: law law:wrk-strong-and-slow (Strong and slow) {lean="none: a rule for a choice, from measured numbers of two kinds"}
Where a metal must not get loose in a place full of other metals and other ligands, a large constant is not enough. If the complex stays only for a short time, the clock decides whether its metal comes out, and the constant decides how much would come out in the end.
:::

This is the answer to *Predict*. After about ninety minutes half of the agent has left the body [@do2022]. In so short a time nothing gets to its end. The chain could begin to change partners; the ring could not. If you had one question only, you should ask for the time. It is better to ask for both.

::: misconception mis:wrk-strong-never-loses (A strong complex cannot lose its metal)
"With $\log K = 22$ there is practically no free metal, so nothing can happen."

@fig:wrk-map in @sec:wrk-strong-and-slow stands against it. The free metal is indeed tiny at each moment. But it is not a store that is empty once and for all. If zinc takes the ligand or phosphate takes the metal, more comes after it, as fast as the complex lets go. A constant compares two ends. It does not stop anybody on the way.
:::

## What came out later {#sec:wrk-later}

Contrast agents with gadolinium have been approved since 1988. In 2000 doctors described a new and grave illness in which skin and organs harden, and in 2006 it was linked to gadolinium in people whose kidneys had failed, so that the complex stayed in the body for a long time. The risk was high for several complexes with chains and low for those with rings. Warnings and new rules for such patients followed, and after them hardly any new cases were reported [@do2022]. In 2014 signs of gadolinium were found in the brain of patients who had had several such pictures [@do2022]. The European Medicines Agency said on 20 July 2017 that there was no evidence of harm from this. As a precaution it suspended several chain complexes and restricted others, and said that ring complexes hold their metal better and are to be used in the lowest amount that is enough, and only when a picture without them does not do [@emagadolinium2017]. The agency of the United States said on 19 December 2017 that small amounts can stay in the body for months to years, that no harm had been found in people with normal kidneys, and that patients get a leaflet about it [@fdagadolinium2018]. These are statements with a date, and later ones may differ. A person with a question about it asks the doctor who orders the picture. This page is no reason to refuse or to put off a picture that is needed.

::: figure fig:wrk-later {fig=i2-13-what-was-found-later width=1}
The years on one line. Between the first approval and the first report of the illness lie twelve years, and between the report and the link with gadolinium six more.
:::

Read the line once more as a chemist. The constants had been known from the start, and they had looked good.

## Four numbers that pull {#sec:wrk-four-numbers}

| What the picture needs | Number | What it costs |
| --- | --- | --- |
| a strong magnet | 7 single electrons | the free ion does harm |
| water on the metal | 1 free place | one hand less for the ligand |
| water that changes | 108 ns at 37 °C | the ion must stay fast on this one place |
| a metal that stays | $\log K$ above 20 *and* a half-life of years | the ligand must be closed on eight sides |

Here is the difficulty in one line. The same ion has to be labile in one place and inert in the other eight. By itself it is labile everywhere: a gadolinium with only water round it changes them all in billionths of a second. The slowness comes from the ligand and from nothing else.

| Question | Answer |
| --- | --- |
| Metal | gadolinium(III), seven f electrons |
| Neighbours | four nitrogen, 265 to 268 pm; four oxygen, 236 to 238 pm; one water, 246 pm |
| Gap | tiny, and without a role |
| Spin | seven single, moment 7.94 |
| Strength and time | $\log K$ = 24.7; loss of the metal: years; loss of the water: 108 ns |
| **The job hangs on** | **the spin, and on time in two ways** |
| What goes wrong | a chain lets go, however large its constant |

::: check chk:wrk-which-agent
Four made-up complexes of gadolinium are on offer.

| | $\log K$ | loses its metal (half-life, pH 5) | waters on the metal | a water stays |
| --- | --- | --- | --- | --- |
| A | 25 | 40 years | 0 | not applicable |
| B | 23 | 10 minutes | 1 | 100 ns |
| C | 22 | 30 years | 1 | 200 ns |
| D | 25 | 40 years | 1 | 3 minutes |

1. Which one would you study further, and what is wrong with each of the other three?
2. B has a larger constant than C. How much less free metal is this, in water with nothing else?
3. Which question could you still not answer for your choice?
:::

**Look back.** Seven electrons, one window, and a ring that does not let go. Strong was not enough. In the last case nobody asks for years: the metal has to be taken, and then it has to be given back.
