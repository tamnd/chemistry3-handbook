---
title: Where the picture fails
---

So far bands have explained everything that we asked. This section is about solids for which they give the wrong answer, and not by a little.

## The odd number {#sec:mse-odd-number}

In @ex:mse-count we found one sure case. If the cell brings an *odd* number of electrons, some band must be partly full, and the solid must be a metal. An even number may give a gap, an odd one cannot.

Now take cobalt(II) oxide. It has the structure of salt, one cobalt and one oxygen atom for each point of the lattice. Cobalt has nine outer electrons and oxygen has six. That makes 15, an odd number. So it must be a metal.

It is one of the best insulators that people know [@wikipediamottinsulator2026].

In 1937 two scientists in the Netherlands, Jan de Boer and Evert Verwey, showed that this was no single accident. Several oxides of the metals in the middle of the periodic table should conduct by the count, and do not [@wikipediamottinsulator2026]. The count is right. The rule is right. So one of the assumptions is wrong.

## Nickel oxide refuses {#sec:mse-nickel-oxide}

The best-known example is nickel oxide. It has the structure of salt too, and when there is one oxygen for each nickel it is green [@wikipedianickeloxide2026]. (Compounds of nickel are known to cause cancer [@ntpnickel2021]. It stays in the book.)

Count again. The Ni²⁺ ion has eight d electrons. Six oxygen neighbours split the five d orbitals into a lower group of three and an upper group of two (@sec:cfs-sorted). The lower group takes six electrons and is full. The upper group has places for four and gets two. It is *half full*. In a crystal the orbitals of the upper group make a band, and a half-full band means a metal (@fig:mse-nickel).

::: figure fig:mse-nickel {fig=m2-08-nickel-oxide-refuses width=1}
Nickel oxide. Left: what the count of Chapter 7 says, a band that is half full. Right: what is found, a gap of 3.7 eV [@strehlow1973].
:::

What is found is a gap of 3.7 eV, wider than that of zinc blende. By @eq:mse-edge the edge lies at 335 nm, in the ultraviolet. And the green? It is no gap colour. You can say so without a measurement, for no gap makes green. It comes from the d electrons of the single nickel ions, like the red of ruby.

## The price of two on one ion {#sec:mse-price}

What did we forget? Look at how a current starts in nickel oxide. An electron must leave its ion and go to the next one. Before, both ions have eight d electrons. Afterwards one has seven and the other has *nine* (@fig:mse-price).

::: figure fig:mse-price {fig=m2-08-two-electrons-on-one-site width=1}
A row of ions with one movable electron on each. If one electron goes to its neighbour, two of them sit close together and push each other apart. This costs the price $U$.
:::

The two electrons that now share one ion are both negative, and they are close. They push each other apart. So the step costs energy. We call this price $U$. In Chapter 7 the price did not appear, because we solved the chain for *one* electron and then filled the rungs one after another, as if no electron saw where the others are.

::: informal (An experiment for the head)
Take a copper wire and pull it, in your mind, until the atoms are one metre apart. By Chapter 7 the band is now as thin as a hair, but it is still half full. So the wire should still be a metal. Would you believe that single atoms, one metre apart, carry a current? To pass a charge along, some atom must take a second electron and another must lose its only one. That costs several electronvolts, and nobody pays them.
:::

So two things work against each other. When the electron can move from atom to atom, its band is wide, and it gains energy. The gain is about as large as the width $W$ of the band. When two electrons meet on one atom, the price is $U$.

- If $W$ is much larger than $U$, the electrons run through the whole crystal. The bands are a good picture. This holds for sodium, copper, silicon and diamond, whose s and p orbitals reach far.
- If $U$ is larger than $W$, each electron stays at home. The solid is an insulator, although its band is half full.

The d orbitals of nickel in the oxide are small and lie deep in their ion. Their links are weak, the band is narrow (@sec:rtb-width), and $U$ wins. Such a solid is called a *Mott insulator*, after Nevill Mott, who explained nickel oxide in this way in 1949 [@wikipediamottinsulator2026].

::: example ex:mse-which-wins (Three chains)
*A chain has one electron on each atom, and $U = 5$ eV. Its links are $|\beta| = 3$, $1$ and $0.1$ eV. In which of the chains is the picture of bands safe?*

*The width.* A chain has $W = 4|\beta|$ (@eq:rtb-band). That gives 12, 4 and 0.4 eV.

*Compare with 5 eV.* In the first chain the width is more than twice the price: a metal, and the bands are a fair picture. In the last one the price is more than ten times the width: an insulator, with one electron at home on each atom.

*The middle.* Here 4 stands against 5. No simple picture is right, and nobody can say it with a rule of thumb. The solids in this middle are among the hardest and the most studied of all.

*Back.* The count of electrons was the same in all three. The filling is only half of the answer. The other half is the size of the links.
:::

## What stays {#sec:mse-what-stays}

Which sentence of Chapter 7 broke? Not "orbitals overlap and make waves", and not "count the seats". It was the silent one: *each electron can be treated as if the others were a smooth cloud.* For wide bands it is a good sentence, for narrow ones it is false.

This is how a good model ends. It does not fade away in a fog. It says clearly where it holds, and the place where it breaks tells you what was missing. There are other places too. In @sec:rtb-by-itself a chain that should be a metal opened a gap by moving its atoms. There the atoms were the reason, and here it is the electrons themselves.

::: check chk:mse-refuses
1. Magnesium oxide has the same structure as nickel oxide and is an insulator too. Is it a Mott insulator?
2. You press a Mott insulator, so that its atoms come closer. What happens to $W$, what to $U$, and what could happen to the solid?
3. Which assumption is wrong for nickel oxide, and why does it do no harm for sodium?
:::
