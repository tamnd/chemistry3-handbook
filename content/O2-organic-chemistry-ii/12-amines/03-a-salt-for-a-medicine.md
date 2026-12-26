---
title: A Salt for a Medicine
---

Back to the plate. You know now that the nitrogen atom of trimethylamine has a free pair, and that its partner has the number 9.80. What does this say about a drop of lemon juice? And what has it to do with the pharmacy?

## Which share is free? {#sec:amn-free-share}

An amine in water is always two things at once: some molecules with the proton, and some without. The pH decides how many of each.

::: derivation der:amn-free-share (The share that is free) {lean="none: two lines of algebra from the balance of an acid"}
Call the free amine B and its partner BH⁺. The partner is an acid, and its constant is
$$ K_\mathrm{a} = \frac{[\ce{B}]\,[\ce{H3O+}]}{[\ce{BH+}]}. $$

*First step.* Bring the two forms to one side and take ten to the power of the logarithms, as in @der:buf-ratio:
$$ \frac{[\ce{BH+}]}{[\ce{B}]} = \frac{[\ce{H3O+}]}{K_\mathrm{a}} = 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}. $$

*Second step.* The share $f$ of the free amine is B divided by both together. Divide above and below by $[\ce{B}]$:
$$ f = \frac{[\ce{B}]}{[\ce{B}] + [\ce{BH+}]} = \frac{1}{1 + 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}}. $$ {#eq:amn-free}

*Check.* If the pH is equal to p$K_\mathrm{a}$, the power is $10^0 = 1$ and $f$ is one half. If the pH goes up, the power gets small and $f$ goes towards 1. In a liquid with few protons the amine is free, and that is what you expect.
:::

::: figure fig:amn-free-ph {fig=o2-12-free-against-ph width=1 interactive=free-and-salt}
The free share of three medicines against the pH. The three curves have one shape and stand at three places. Each one passes one half where the pH is equal to the number of the partner. On a screen you can move the pH and the partner.
:::

Look at the shape in @fig:amn-free-ph. All the change happens in a narrow window, about two units to each side of the number. Outside it, the amine is nearly all salt or nearly all free. But "nearly all" is not "all", and the little rest can be what matters.

::: example ex:amn-lemon (A drop on the fish)
*The partner of trimethylamine has 9.80 [@iupac2026]. Lemon juice has a pH between 2.0 and 2.6 [@fda2007]. Which share of the amine is free at pH 7.0, and which share at pH 2.5?*

*Guess first.* Will the share fall to a half, to a hundredth, or to less?

*At pH 7.0.* The power is $10^{9.80 - 7.0} = 10^{2.80} = 631$, and
$$ f = \frac{1}{1 + 631} = \qty{0.0016}{}. $$
That is 0.16 %. One molecule in about 630 is free. You smell the fish by this one.

*At pH 2.5.* The power is $10^{7.30} = \qty{2.0e7}{}$, so one molecule in twenty million is free. The share is 0.000005 %.

*The ratio.* $\qty{1.58e-3}{} / \qty{5.0e-8}{} \approx \qty{32000}{}$. What flies into the air comes from the free form only. If all else is the same, there is about thirty thousand times less of it over the plate.

*Check.* From pH 7.0 to 2.5 there are 4.5 units, and $10^{4.5} = \qty{32000}{}$. Far from its number, an amine loses a factor of ten with each unit.
:::

::: figure fig:amn-lemon-numbers {fig=o2-12-lemon-in-numbers width=1}
The same amount of trimethylamine at two pH. Before the lemon one molecule in 630 is free, and it can leave the water. With the lemon it is one in twenty million. No molecule has been destroyed.
:::

Do not take the number 32,000 for a promise. On a real plate the juice mixes with the fish, and the fish takes up a part of the acid. So the pH where they touch is higher than that of the juice. There are other molecules with a smell, too, and not all of them are amines. And the lemon has a strong smell of its own. The number tells the direction and shows how much room there is. How much of it a nose notices is a question for the home lab.

## What the packet says {#sec:amn-hydrochloride}

Take a packet from a pharmacy and read the small print. Often there is a name in two parts, and the second word is *hydrochloride*.

::: figure fig:amn-packet {fig=o2-12-packet-says-hydrochloride width=1}
A packet that we have invented, for an amine that we do not name. The first word is the amine. The second word says that it has a proton on it, and that a chloride ion goes with it.
:::

You can read this word now (@fig:amn-packet). An amine has taken a proton from hydrogen chloride, HCl. It is an ion with a plus charge, and beside it stands a chloride ion. The two together are a salt. More than two hundred substances in the book of medicines of Europe carry the word [@wikipediahydrochloride2026].

What is it good for? It is the lemon once more.

- *The free amine* is often an oil or a soft solid. It mixes well with fat and badly with water, if its carbon part is large.
- *The salt* is made of ions. It is a solid that often keeps longer, and it often mixes better with water and so gets into the liquids of the gut more readily [@wikipediahydrochloride2026].

So the word tells you in which form the substance *lies in the packet*. It does not say in which form it is in your body. For that, something else decides, and you know what.

Here is the point that is easy to miss. In the blood the pH is held at 7.4 (@sec:buf-blood-ph). An amine that comes in as a salt and one that comes in free have the same balance there after a moment. In each case @eq:amn-free gives the share, and it asks for the pH and for the number of the partner. It does not ask how the substance arrived.

## A wall of fat {#sec:amn-wall-of-fat}

Every cell of your body has a thin skin. The inside of this skin is made of the long chains of fats, and it is only a few nanometres thick. An ion does not like it there. In water it has a crowd of water molecules round it, and in the fat it would have to stand without them.

::: figure fig:amn-wall {fig=o2-12-wall-of-fat width=1}
A first picture of a wall of fat between two places with water. The free amine passes. The ion stays in the water. When a free molecule has left, one of the ions gives its proton away and takes its place.
:::

A medicine that has to go from one side to the other needs both forms. It needs the salt, to be carried in water. It needs the free form, to slip through the fat (@fig:amn-wall). And a single proton is the change of clothes between the two.

::: example ex:amn-blood (Your prediction)
*A medicine is an amine, and its partner has 9.0. Which share is free in the stomach, at pH 1.5, and which in the blood, at pH 7.4?*

*In the stomach.* $f = 1/(1 + 10^{7.5}) = \qty{3.2e-8}{}$. That is 0.000003 %, one molecule in thirty million.

*In the blood.* $f = 1/(1 + 10^{1.6}) = 1/40.8 = 0.025$. That is 2.5 %, one in forty.

*So* the free share is nearly 800,000 times larger in the blood. An amine passes the wall of the stomach badly.

*Two others in the blood.* A partner of 8.0 gives 20 %. Pyridine, with 5.23, is free to 99 %.

*Check.* The first one is 7.5 units away from its number, and $10^{-7.5} = \qty{3.2e-8}{}$. The two that lie on the side of the acid follow the short rule. Pyridine is on the other side, so nearly all of it must be free.
:::

Look at your prediction from the beginning of the chapter. Did you have the right place? And were you as far away with the size as most of us are? A guess of "half" for the blood is common, because 7.4 and 9.0 look like neighbours. They are a factor of forty apart.

Now a worry. If only 2.5 % of a medicine can pass, are the other 97.5 % lost? No. When a free molecule has gone through the wall, the balance on this side is disturbed, and an ion gives its proton away. The proton moves fast. So the ions are a store, and the free ones are the door. A small share makes the way slow, and it does not make it impossible.

This picture is a first one. Bodies have other doors. There are gaps between cells, and there are proteins that carry a molecule through. For some medicines these matter more than the fat. The pH tells you what one wall does and not what a body does.

## Why the dentist has to wait {#sec:amn-dentist}

A tooth hurts badly. The tissue round it is inflamed. The dentist gives an injection, and it does not work as well as it should. This happens, and one reason for it is a pH.

The substances that make a small part of the mouth numb are weak bases, and most of them are sold as hydrochlorides. They have to get *into* the nerve, and only the free form passes its wall. Inside, a part of it takes a proton again, and it is this ion that closes the door through which the signal would run [@wikipedialocalanesthetic2026]. So the molecule needs both of its forms, one after the other.

::: figure fig:amn-dentist {fig=o2-12-dentist-and-inflamed-tooth width=1}
The same amine beside a nerve in healthy tissue and in inflamed tissue. Where it is more sour, fewer molecules are free, and fewer get in. Inside the nerve the ion does the work.
:::

Inflamed tissue is more sour than healthy tissue. Take lidocaine, which dentists use a lot [@wikipedialidocaine2026]. Its partner has about 7.9 [@pubchemlidocaine2026]. At pH 7.4 the free share is 24 %. If the pH falls to 6.4, it is 3.1 %. One unit costs a factor of about eight. (The 6.4 is a number for the sum. We have no measured pH of an inflamed tooth.)

Lidocaine has two nitrogen atoms. One is a part of an amide, and the other one is a tertiary amine. You know without a table which of them has the number 7.9.

Is the pH the whole story? The article that we read is careful. It says that sour tissue *partly* reduces the action, and that this is *partly* because of the ions. So two times it leaves room for something else. A good story with one cause is often a half of the truth.

::: check chk:amn-stomach-blood
Three medicines and two places are in @fig:amn-check-stomach. Give the free share to two figures at most.

1. Propranolol is a medicine for the heart. Its partner has 9.5 [@pubchempropranolol2026]. How much is free at pH 1.5, and how much at pH 7.4?
2. Trimethoprim works against bacteria. Its partner has 7.1 [@iupac2026]. How much is free in the same two places?
3. The third molecule has a nitrogen atom with *four* carbon neighbours. How much is free, and what does this tell you about a wall of fat?
4. Somebody says: "The hydrochloride is a salt, so it is always charged, and it can never get into a cell." What is wrong?
:::

::: figure fig:amn-check-stomach {fig=o2-12-check-stomach-or-blood width=1}
For questions 1 to 3. Three medicines, a stomach and a drop of blood.
:::
