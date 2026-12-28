---
title: The Rope
---

Back to the dark hall. Two people with a rope of one metre between them meet each other all the time. We wanted to know how many people without a rope would have to stand in the hall to make up for it. Now you can turn this question into a number that you measure.

## One question, two units {#sec:nbr-effective}

Take a reaction between two groups. Once they sit in two molecules, and the rate constant is $k_\mathrm{two}$ in L/(mol s). Once they sit in one molecule, and it is $k_\mathrm{one}$ in 1/s. Which one is faster? You cannot say. It is like asking whether a train is faster than a road is long. The units do not fit.

But you can ask at which concentration of the free partner both are *equally* fast. At the concentration $c$ the free pair reacts with $k_\mathrm{two}\,c$ per second. Set this equal to $k_\mathrm{one}$.

::: definition def:nbr-effective-molarity (Effective molarity) {lean="none: a definition, a ratio of two measured constants"}
The **effective molarity** of a group in a molecule is the ratio
$$ \mathrm{EM} = \frac{k_\mathrm{one}}{k_\mathrm{two}} $$ {#eq:nbr-em}
of the rate constant inside one molecule and the rate constant of the same reaction between two molecules. Its unit is mol/L.
:::

::: figure fig:nbr-em-hand {fig=o3-12-effective-molarity-by-hand width=1}
Two constants, their units and their ratio. First row: a model. The other rows: one bond between two pieces, once free in water and twice held side by side in a double strand of DNA, at 37 °C. Data: [@catalano2016].
:::

::: example ex:nbr-rope (Tied and free)
A model reaction has $k_\mathrm{one} = 0.020$ per second with the rope and $k_\mathrm{two} = 1.0 \times 10^{-4}$ L/(mol s) without it.
$$ \mathrm{EM} = \frac{\qty{0.020}{}\ \mathrm{s}^{-1}}{\qty{1.0}{} \times 10^{-4}\ \mathrm{L\,mol^{-1}\,s^{-1}}} = 200\ \mathrm{mol/L}. $$

*Can you fill such a flask?* Pure water has 55 mol of molecules in a litre, and water molecules are small. With 200 mol/L each partner would have a space of $1/(200 \times 6.022 \times 10^{23})$ L, which is 8.3 cubic ångströms. That is a cube with an edge of 2.0 Å. Not even one water molecule fits into it. So no solution can do what the rope does.
:::

The two measured values of @fig:nbr-em-hand are 11 and 25 mol/L. They are not large, for the double strand is not made for this reaction. But they are real, and they come from one piece of work with one clock.

::: figure fig:nbr-crowd {fig=o3-12-crowd-that-does-not-fit width=1}
Boxes with an edge of 10 Å, each with the number of partners that belongs to its concentration. Left 1 mol/L: on average 0.6 partners, so many boxes are empty. In the middle 55 mol/L, the 33 molecules of water. Right 200 mol/L: 120 partners in the same box. The circles have the true size of water, and they do not fit.
:::

People often take the effective molarity for a real concentration, as if there were 200 mol of something somewhere. There is not. In the molecule there is exactly *one* partner. The number says how well he stands.

## How long should the rope be? {#sec:nbr-length}

::: figure fig:nbr-rope-lengths {fig=o3-12-rope-of-different-length width=1}
Two groups on one molecule with a chain between them: too short, right, and too long. With the short one they cannot touch, or only if the angles bend. The long one has a large space to get lost in.
:::

If the chain is too short, the groups cannot meet at all, or only with bent bonds, and that costs energy (@fig:nbr-rope-lengths). If it is too long, they swim about far from each other. In between lies the best length, and it is short. A ring with five or six members on the pass is often the winner. You know such rings from the chapter on strain in this volume.

How fast does the help fade with the length? For a *long soft* chain there is a clean answer.

::: figure fig:nbr-chain-length {fig=o3-12-chain-length-and-rate width=1}
The effective concentration at the two ends of a soft chain of protein, against the number of its links, as a part of the value at 20 links. The line is the measured power, −1.46, for chains without charge between 20 and 120 links [@sorensen2019].
:::

Charlotte Sørensen and Magnus Kjaergaard built protein chains with 20 to 120 links and tied two partners to their ends. Twice the length leaves $2^{-1.46}$, that is 36 percent. Why about −1.5? A chain that wanders without a plan spreads its end over a ball whose radius grows with the square root of the length. The volume grows with the third power of the radius, so with the length to the power 1.5. And the more volume, the thinner the partner. The rope makes a concentration, and you can compute it from a volume. With the hall you did the same in two dimensions.

## A neighbour in the molecule {#sec:nbr-neighbour}

::: definition def:nbr-neighbouring-group (Neighbouring group) {lean="none: a name for a role in a mechanism"}
**Neighbouring group participation** is the case where a group in the same molecule takes part in the slow step, and is not the group that leaves or the one that is changed in the end.
:::

You have met one in biology. In RNA the OH group beside each link can attack the link, and DNA does not have this group (@sec:dna-rna-breaks). Now look at a tablet.

Aspirin is an ester with an acid group as its neighbour on the ring. It is harmful when it is swallowed in a larger amount [@pubchem2026]. Questions about a medicine belong to a doctor or a pharmacist. Here we ask only what happens to it in water. Water takes the ester apart, as it does with every ester. H⁺ helps below about pH 2.4, and OH⁻ above about pH 8.5 [@delattre2025]. Between them lies a long stretch where neither of them counts. First the curve rises, while the acid group loses its proton. Above about pH 4.5 nearly all molecules have lost it, and the curve is flat. This is the fourth shape of @fig:nbr-shapes.

On the flat part aspirin should be as patient as its cousin without the acid group, phenyl ethanoate (phenyl acetate). It is not. At 25 °C and a pH near 7 the constants are $5 \times 10^{-6}$ to $7 \times 10^{-6}$ per second for aspirin [@delattre2025]. For the cousin the 38 days of O2 give $2 \times 10^{-7}$ (@sec:acy-three-constants). The two were measured in different waters, so say "some thirty times". The neighbour does something.

::: figure fig:nbr-aspirin {fig=o3-12-aspirin-helps-itself width=1}
Two proposals for what the neighbour does in aspirin. Above, it attacks the ester by itself. Below, it takes a proton from a water molecule while this one attacks. Both have the same rate law.
:::

Both proposals of @fig:nbr-aspirin are chemistry that you know, and the rate cannot choose between them. On both passes stand the same atoms, but for one molecule of water, and nobody can count water in water. So what would prove one of them wrong?

Look at where the oxygen atom of the water ends up. In the lower proposal the water attacks the ester, so its oxygen atom goes to the small piece, the ethanoic acid. In the upper one a new link forms first between the two acid groups. When water opens it, it can come from either side. Then some of the new oxygen must turn up in the *large* piece with the ring. Do the reaction in water with heavy oxygen, and weigh the large piece. The answer of A. R. Fersht and A. J. Kirby is in the title of their paper of 1967, "Intramolecular general base catalysis": the lower one [@fersht1967]. The neighbour does not touch the ester. It holds the door for the water.

## Two turns make none {#sec:nbr-two-turns}

The other kind of neighbour does touch. Remember what happens when a partner attacks from behind and a group leaves in front: the carbon atom turns inside out, like an umbrella in the wind (@def:sub-walden-inversion).

::: figure fig:nbr-holds-place {fig=o3-12-neighbour-holds-the-place width=1}
A ring of six with a bromine atom and an ethanoate group side by side, one up and one down. The neighbour pushes the bromide out from behind and sits on both carbon atoms for a while. Then a partner from outside, here a second ethanoate ion, opens one of the two bonds, again from behind. In the product the two groups stand as they did at the start, one up and one down.
:::

In @fig:nbr-holds-place the carbon atom turns *twice*. After two turns it looks as it did at the start, only with another guest. If you did not know about the neighbour you would be puzzled: an attack from behind should turn it once. So a product with the *same* side, where you expect the other one, is a trace of a neighbour.

There is a condition. The helper must reach the back of the carbon atom. On a ring it can do so only if it stands on the other side of the ring than the group that leaves.

::: figure fig:nbr-turn {fig=o3-12-neighbour-turn width=1 interactive=neighbour-turn}
The two partners of the ring in space. A program computed them with the free oxygen atom of the helper 2.4 Å from the carbon atom that holds bromine (dashed). Left, the two groups are on opposite sides of the ring, and the oxygen atom comes from behind. Right, both are on the same side, and it comes from the side. In the reader you turn both molecules.
:::

A push from behind means that the oxygen atom, the carbon atom and the bromine atom stand on one line, with 180° at the carbon atom. The left molecule of @fig:nbr-turn comes near it, with 152°. The right one has 96°. The program tried sixty shapes of it at this distance, and none had more than 101°. So the two partners differ in their atoms' *places* only, and one of them has a helper and the other one has not. Such a pair is a gift for an experiment: compare their rates, and you see what the neighbour is worth.

## How to catch a neighbour {#sec:nbr-catch}

You have four traces now. None is enough by itself.

- The reaction is *faster* than that of a twin without the neighbour, and more than the guest effect of Chapter 7 explains.
- The *shape* over the pH bends where the neighbour gives its proton away.
- The *hand* stays, where one turn was expected.
- A *label* turns up in a place that only a detour can explain.

## Before you go on {#sec:nbr-check-four}

::: figure fig:nbr-check-neighbour {fig=o3-12-check-neighbour-or-not width=1}
Five esters. In all of them water could take the ester apart.
:::

::: check chk:nbr-neighbour
1. In which molecules of @fig:nbr-check-neighbour can the acid group reach the ester? In which not?
2. Which molecule is the best twin without a neighbour for number 1, and why is number 2 a better twin than you may think?
3. A bond inside a molecule forms with 0.5 per second. Between two molecules the same one needs 0.01 L/(mol s). How large is the effective molarity? Can a flask have it?
4. Somebody writes: "EM = 3 × 10⁴, so the reaction is 3 × 10⁴ times as fast." What is missing?
:::
