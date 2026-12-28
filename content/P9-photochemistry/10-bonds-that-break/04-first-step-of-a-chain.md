---
title: The First Step of a Chain
---

Half of the pairs have closed again, others were calmed, and only a few radicals are left. Is this the end of the story? For a chain it is the beginning.

## Light at the door only {#sec:ktn-door}

Chlorine is a yellow-green gas. Its bond costs 243 kJ/mol [@cox1989], and light up to 493 nm has as much. One photon gives two chlorine atoms. In methane or in hydrogen each atom starts a chain: it takes a hydrogen atom, a new radical is left, and this one takes a chlorine atom from the next molecule (@sec:rad-wheel). Up to a million molecules of hydrogen chloride were found for one photon [@wikipediaquantumyield2026]. Hydrogen with chlorine explodes in light, and that is why we only tell of it.

::: figure fig:ktn-door {fig=p9-10-light-only-at-the-door width=1}
One photon and what comes after it. The photon opens a molecule of chlorine at the door. Behind the door each turn hands the single electron on. No light is needed there, and the photon's colour is forgotten.
:::

Where does light have a say here, and where does it not?

*It decides how many chains start.* More photons, more starts.

*It decides nothing about a turn.* The radical in turn 500 does not know whether its chain began with violet or with blue light, or with heat. Suppose that the photon was larger than it had to be, 342 kJ/mol at 350 nm. Then the two atoms are born with 99 kJ/mol too much, and they fly fast. After a few bumps this has become heat, and they are like all other chlorine atoms.

*It does not pay for the product.* The energy that comes out was in the starting substances all the time (@ex:qyd-a-million).

So a chain has two separate questions. Who opens the door, and how often? This is photochemistry. How long does each chain run? This is kinetics, and P4 has answered it (@def:whl-chain-length).

## After the light has gone {#sec:ktn-after-the-light}

If the light has a say only at the door, the chains should go on in the dark. They do. In 1949 Ronald Norrish and George Porter printed the first report on a way to look at such things. A strong flash makes many radicals at once. Then it is dark, and one can watch what the radicals do [@norrish1949; @norrish1967]. The same Norrish has given the two roads of the ketone their name. How the method grew from there is told in @sec:jum-norrish-and-porter.

::: figure fig:ktn-dark {fig=p9-10-dark-after-the-flash width=1}
A flash of a thousandth of a second at time zero, then darkness: a model. Above, the radicals that are left. Below, the product that each radical of the flash has made so far. The product grows long after the light has gone.
:::

What ends it? The radicals find each other in pairs. At first there are many, and pairs are frequent. Later a radical has to look for a long time, and all this time it makes product.

::: example ex:ktn-dark (Ten seconds in the dark)
*The question.* A flash leaves $n_0 = 1.0 \times 10^{-9}$ mol/L of radicals. A radical makes 1000 molecules of product in a second. Radicals end in pairs with $k_\mathrm{e} = 1.0 \times 10^{9}$ L/(mol s). (The numbers are invented, but their size is a common one.) How much product has each radical made after ten seconds of darkness?

*The radicals.* Each meeting takes away two, so $n = n_0/(1 + 2k_\mathrm{e}n_0t)$. This is the law of second order (@law:fad-any-order). Here $2k_\mathrm{e}n_0 = 2.0$ in a second. After half a second half of them are left, after ten seconds one of 21.

*The product.* Add up what each radical makes while it lives, 1000 in a second. That gives
$$ \frac{1000}{\qty{2.0}{}} \ln(1 + \qty{2.0}{}\,t) $$
for each radical of the flash, with $t$ in seconds. For ten seconds it is $500 \times \ln 21 = 1522$ molecules.

*Look back.* The flash lasted 0.001 s. In this time a radical made *one* molecule. All the others were made in the dark. And the sum has no end: the logarithm grows for ever, only more slowly each time. In a real flask something else stops the last radicals, the wall or a trace of oxygen.
:::

## Why this counts for a chair {#sec:ktn-counts-for-a-chair}

A chain is a lever. If each photon that breaks something moves a thousand molecules, a small yield at the door is enough for a large damage. It also tells you where to stand when you want to stop it. You can guard the door, or you can catch the radicals behind it. And closing the door does not stop the chains that are already running.

But the lever has a weak side. When more light comes, more radicals live at the same time, and they find each other sooner. So the chains get shorter, and the rate grows only with the square root of the light (@law:whl-square-root-of-light). Four times the light makes twice the product, *if* the chains end in pairs. In a solid plastic many chains end in other ways, and then this law does not hold as it stands.

::: check chk:ktn-door
1. Two flasks with the same chain reaction take the same number of photons. One gets light of 480 nm and the other 360 nm. Does one of them make more product?
2. The light is switched off, and the product still grows for some seconds. A friend says: "Then the molecules must have stored the light." What do you answer?
3. In a chain that ends in pairs, a flash of twice the strength leaves twice as many radicals. Does each radical make more product or less?
4. A catcher is added that takes each radical away after a millisecond on average. How many molecules does a radical of our example make then?
:::
