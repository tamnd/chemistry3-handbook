---
title: Giver and Taker at Once
---

A proton is one thing that a molecule can give away. An electron is another. If light makes a new acid, does it also make a new giver of electrons? It does, and it makes a new taker too. Both at the same time, in the same molecule.

This sounds like a contradiction. A substance that gives electrons easily, such as sodium, does not take them easily. How can one molecule become better at both?

## One place high, one place low {#sec:nap-boxes}

Look at the levels of the electrons. In the dark all low levels are full, with two electrons in each. The highest full level holds its electrons well. The lowest empty level lies far up, and an electron from outside would have to climb there.

Then a photon lifts one electron from the highest full level to the lowest empty one. Two things have changed.

- There is an electron *high up*. It is held weakly, and it can leave more easily than any electron of the dark molecule.
- There is a gap *low down*. An electron from outside can fall into it, and this is a much better place than the high empty level of the dark molecule.

::: figure fig:nap-boxes {fig=p9-08-boxes-that-changed width=1}
The two levels that matter, before and after the photon. The dark molecule on the left gives and takes with difficulty. The excited one on the right gives from above and takes below.
:::

So there is no contradiction. The molecule gives from one place and takes at another. It is like a house from which one has carried a stone from the cellar to the roof. The stone on the roof falls easily, and the hole in the cellar is easily filled.

::: definition def:nap-excited-redox (Redox of an excited state) {lean="none: a definition, with nothing to prove"}
The **redox of an excited state** is the giving or the taking of an electron by an excited molecule M\*. The pair (M⁺/M\*) belongs to the giving, and the pair (M\*/M⁻) to the taking. Each pair has a standard potential of its own.
:::

Remember how a pair is written: first the partner that has fewer electrons, then the one that has more (@sec:nad-who-takes). In (M⁺/M\*) the excited molecule stands second, so it is the giver. In (M\*/M⁻) it stands first, so it is the taker.

## A loan in volts {#sec:nap-loan}

Nobody can hold an electrode into a solution of M\* and wait for the needle to come to rest. But you can go round a square again. This time the level sides are not protons but electrons.

::: derivation der:nap-potentials (Two potentials from one energy of light) {lean="none: a sum of steps round a cycle, and a division by Faraday's constant"}
**What we want.** $E^\circ(\ce{M+}/\ce{M}^*)$ and $E^\circ(\ce{M}^*/\ce{M-})$, from the potentials of the dark molecule and from $E_{00}$.

**Step 1. The way of the giver.** Take an electron up: $\ce{M+} + \ce{e-} \to \ce{M}$ has $\Delta G^\circ = -F E^\circ(\ce{M+}/\ce{M})$ (@eq:ele-gibbs, with $z = 1$). Then lift M with light, which costs $E_{00}$. The sum is $\ce{M+} + \ce{e-} \to \ce{M}^*$, and it has
$$ \Delta G^\circ = -F E^\circ(\ce{M+}/\ce{M}) + E_{00} . $$
Divide by $-F$:
$$ E^\circ(\ce{M+}/\ce{M}^*) = E^\circ(\ce{M+}/\ce{M}) - \frac{E_{00}}{F} . $$ {#eq:nap-giver}

**Step 2. The way of the taker.** Go down first: $\ce{M}^* \to \ce{M}$ sets $E_{00}$ free. Then take an electron up: $\ce{M} + \ce{e-} \to \ce{M-}$ has $-F E^\circ(\ce{M}/\ce{M-})$. The sum is $\ce{M}^* + \ce{e-} \to \ce{M-}$, and
$$ E^\circ(\ce{M}^*/\ce{M-}) = E^\circ(\ce{M}/\ce{M-}) + \frac{E_{00}}{F} . $$ {#eq:nap-taker}

**What we took for granted.** As before, $E_{00}$ stands for a free energy. And nothing is said yet about the work that it takes to bring two charged partners together or to part them. For ions in water this is a small term, for ions in a poor liquid it is not.

**Check.** Without light $E_{00}$ is zero, and the potentials are those of the dark molecule. With light the giver goes down on the scale, which means "gives more easily", and the taker goes up, which means "takes more easily".
:::

The two equations carry the same number, once with a minus and once with a plus. *One photon lends its volts to both sides at once.* But it is a loan and not a gift, and it can be used only once: when the electron has left from above, the molecule is M⁺ and no longer M\*.

::: example ex:nap-loan (What red-orange light is worth)
*The question.* An excited molecule glows at 620 nm. How many volts does its light lend? A dark dye that we invent has $E^\circ(\ce{M+}/\ce{M})$ = +1.10 V and $E^\circ(\ce{M}/\ce{M-})$ = −1.20 V. What are the potentials of its excited form?

*Guess first.* Visible light lies between 1.8 and 3.1 eV. For orange-red it should be near 2.

*Work.* A mole of photons of 620 nm carries $119{,}627/620$ = 192.9 kJ. Divide by $F$ = 96.485 kJ/(mol V), and you get 2.00 V. Then
$$ E^\circ(\ce{M+}/\ce{M}^*) = \qty{1.10}{} - \qty{2.00}{} = -\qty{0.90}{}\ \mathrm{V}, \qquad E^\circ(\ce{M}^*/\ce{M-}) = -\qty{1.20}{} + \qty{2.00}{} = +\qty{0.80}{}\ \mathrm{V} . $$

*Look back.* In the dark this dye is a dull thing. It gives an electron only to a partner that is more positive than +1.10 V, and it takes one only from a partner that is more negative than −1.20 V. In light it gives even better than zinc, whose potential is −0.76 V, and it takes as well as silver ions, with +0.80 V.
:::

::: figure fig:nap-better {fig=p9-08-better-giver-better-taker width=1}
The potentials of the invented dye of @ex:nap-loan on one scale, dark and excited. The more negative ones stand above, as chemists of light like to draw them, because an electron falls downward in such a drawing.
:::

## Can it jump? {#sec:nap-can-it-jump}

You have a scale with the excited molecule on it. Now put a partner beside it, call it Q, and use the rule that you know for cells (@eq:ele-right-minus-left): take the potential of the half that *takes* the electron, and subtract the potential of the half that *gives* it.

- M\* gives to Q: $E^\circ(\ce{Q}/\ce{Q-}) - E^\circ(\ce{M+}/\ce{M}^*)$.
- M\* takes from Q: $E^\circ(\ce{M}^*/\ce{M-}) - E^\circ(\ce{Q+}/\ce{Q})$.

If the result is positive, the jump goes downhill, and the electron can jump by energy. If it is negative, it goes uphill. A step of 0.059 V uphill costs a factor of ten in the equilibrium constant (@eq:ele-log-k).

::: figure fig:nap-who {fig=p9-08-who-can-give-to-whom width=1 interactive=who-can-give-to-whom}
The scale of the invented dye with two partners. On the web page you change the energy of the light and the potentials of the partners, and you read who can give an electron to whom.
:::

Three things must come together before an electron jumps.

1. *Energy.* The jump goes downhill, as you have just computed.
2. *Contact.* An electron does not swim through the liquid. The partners have to come nearly into touch, so that their clouds meet.
3. *Time.* They have to meet before the light is gone.

The second and the third are the same two questions as with the proton. In the next section you will see all three at work in one set of measured numbers.

::: check chk:nap-can-it-jump
In @fig:nap-check-jump you see the scale of an excited dye and three partners.

1. To which partners can the excited dye give an electron?
2. From which partner can it take one?
3. Could the dark dye do any of this?
:::

::: figure fig:nap-check-jump {fig=p9-08-check-can-it-jump width=1}
For @chk:nap-can-it-jump. The numbers are invented.
:::
