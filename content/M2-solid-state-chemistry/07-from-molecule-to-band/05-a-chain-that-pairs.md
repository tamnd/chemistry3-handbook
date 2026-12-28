---
title: A chain that pairs
---

So far all links in the chain were equal. We never asked the chain whether it agrees. Take a row of hydrogen atoms with equal distances and let it go. Any chemist will tell you what happens: the atoms find a partner, and you have a row of H₂ molecules. Short, long, short, long. There is a reason for this in the band, and it does more than explain hydrogen.

## Two links in place of one {#sec:rtb-two-links}

Move each second atom a little to the left. The chain is as long as before, but now it has two kinds of links. A short one with the stronger coupling $\beta_1$ sits inside each pair, and a long one with the weaker coupling $\beta_2$ sits between the pairs. What happens to the band?

::: figure fig:rtb-long-short {fig=m2-07-long-short-long-short width=1}
A chain with equal links, the same chain with pairs, and two orbitals. In the chain with equal links both have the energy $\alpha$. With pairs one goes down and the other goes up.
:::

Look at the middle of the band. There, at $k = \pi/2a$, two orbitals have the same energy $\alpha$, as a wave to the right and a wave to the left are equally good. You can choose the two as in the lower half of @fig:rtb-long-short: the signs go plus, plus, minus, minus, and the second orbital is the first one moved by one atom. In each of them every atom has one neighbour with the same sign and one with the other sign, so the links cancel.

Now let the atoms pair. In the first orbital all *strong* links join like signs. It goes down. In the second one all strong links join unlike signs. It goes up. Where the band had one place in the middle, it now has two, with nothing in between.

::: derivation der:rtb-pair-gap (The gap of a chain with two links) {lean="none: a check of two orbitals by hand on one atom, valid for each atom of the chain"}
Take the first orbital with the size $c$ on every atom. Each atom feels its partner in the pair with the *same* sign through $\beta_1$, and the atom on its other side with the *opposite* sign through $\beta_2$. So on each atom
$$ E c = \alpha c + \beta_1 c - \beta_2 c, \qquad E = \alpha + (\beta_1 - \beta_2). $$
In the second orbital the signs are exchanged, and $E = \alpha - (\beta_1 - \beta_2)$. The distance of the two is
$$ E_\mathrm{g} = 2|\beta_1 - \beta_2|. $$ {#eq:rtb-pair-gap}

*Is there really nothing between them?* For any other wave the two links do not pull exactly against each other. If the wave turns by the angle $\theta$ from one pair to the next, the links add up like two arrows with the angle $\theta$ between them:
$$ E = \alpha \pm \sqrt{\beta_1^2 + \beta_2^2 + 2\beta_1\beta_2\cos\theta}. $$ {#eq:rtb-pair-band}
The root is shortest when the arrows point against each other, and then it is $|\beta_1 - \beta_2|$. So no level comes closer to $\alpha$ than this.

*Test it.* With $\beta_1 = \beta_2$ the gap is zero, and we have the old band. With $\beta_2 = 0$ the pairs do not touch, the gap is $2|\beta_1|$, and this is a row of H₂ molecules with the levels $\alpha \pm \beta_1$.
:::

::: definition def:rtb-gap (Band gap) {concept=band-gap lean="none: a definition of a word, with nothing to prove"}
A **band gap** is a stretch of energy in which a solid has no level at all. Its size $E_\mathrm{g}$ is the distance from the top of the band below it to the bottom of the band above it.
:::

::: example ex:rtb-pair-gap (A small difference, a clear gap)
*A chain has links of $\beta_1 = -2.2$ eV and $\beta_2 = -1.8$ eV. Where are its bands?*

*The gap.* $E_\mathrm{g} = 2 \cdot |-2.2 + 1.8| = 0.8$ eV.

*The outer ends.* All links with like signs give $\alpha + \beta_1 + \beta_2$, that is, 4.0 eV below $\alpha$. The upper end lies 4.0 eV above it.

*The bands.* The lower band goes from 4.0 to 0.4 eV below $\alpha$, the upper one from 0.4 to 4.0 eV above it. Each is 3.6 eV wide.

*Back.* The mean link is still 2.0 eV, and from end to end it is 8 eV, as in @ex:rtb-step. The links changed by a tenth. The ends did not move at all, and the middle fell apart. At 300 K the thermal energy is 0.026 eV, 30 times smaller than this gap.
:::

::: figure fig:rtb-gap {fig=m2-07-gap-opens width=1 interactive=gap-opens}
Energy in eV over $k$, for three pairs of links with the same mean. In the moving picture you make the two links unequal and watch the gap. Model.
:::

One thing in @fig:rtb-gap looks new. The axis ends at $\pi/2a$ and not at $\pi/a$, and there are two curves where there was one. Nothing was lost. The chain now repeats after *two* atoms, and we name each wave by its turn from pair to pair. The upper half of the old curve is folded back to the left, like a strip of paper. For equal links the fold is only a way of drawing. For unequal links the two parts come apart exactly at the fold.

::: check chk:rtb-which-has-a-gap
::: figure fig:rtb-check-gap {fig=m2-07-check-which-has-a-gap width=1}
Three chains of equal atoms, each with one electron for each atom. A thick line is a strong link.
:::

1. Which of the three chains has a gap?
2. In chain b the thin links are cut. What do you have now, and how large is the gap?
3. Chain c goes up and down. Why does this not matter in our model?
:::

## Why the chain does it by itself {#sec:rtb-by-itself}

Now count what the pairing brings. With one electron for each atom, the lower band is full and the upper one is empty. All levels just below the water line went down, and the electrons sit in them. The levels that went up are empty and cost nothing. So the electrons win, for *any* small difference of the links.

What is there on the other side of the bill? The frame of the chain. It has springs too, and a spring that you press by $d$ costs an energy that grows with $d^2$. For the ring of four in @sec:huc-square-gives-way the electrons won in step with $d$, and the square had to give way at the first touch. The chain is a closer race. The electrons win a little more than $d^2$ times a number, because near the fold the levels lie so close to $\alpha$ that a tiny $d$ already moves them a lot. As $d$ gets smaller, this "a little more" gets larger in comparison. So close to the equal chain, the electrons always win against the springs, however stiff the springs are.

::: figure fig:rtb-why-pairs {fig=m2-07-why-the-chain-pairs width=1}
The bill of the pairing. The axis is the change of the links: at 0.1 they are 1.1 and 0.9 times $\beta$. Model with a stiffness chosen so that the lowest place is at 0.1.
:::

The sum in @fig:rtb-why-pairs has a small hill in the middle and a valley on each side. The chain with equal links stands on top of the hill. It can roll to either side, and the two valleys are the same chain, moved by one atom.

::: definition def:rtb-peierls (Peierls distortion) {concept=peierls-distortion lean="none: a definition of a word, with nothing to prove"}
A **Peierls distortion** is the shift of the atoms by which a chain with a partly filled band lowers its energy and opens a gap at the water line.
:::

The name is that of Rudolf Peierls, who showed in the 1930s that a row of sodium atoms with equal distances is not stable at low temperature and turns from a metal into an insulator [@nobelpolymers2000]. A chemist would say that the atoms form bonds. Both are right, and Hoffmann saw it as his job to tell each side what the other one means [@hoffmann1988]. It is also the big brother of the theorem of Jahn and Teller, @law:brk-jahn-teller: levels of equal energy that are filled only in part, and atoms that move until they part.

Is there a real chain that does this? Take a long chain of carbon atoms, each with one hydrogen atom, and with one electron for each carbon atom left over for a p orbital. This is polyacetylene. By our first picture its band is half filled, and it should be a metal. It is not. Its bonds are in turn a little shorter and a little longer, and there is a gap of about 1.7 eV [@nobelpolymers2000]. You met this chain at the end of @sec:huc-colour, where the colours of long molecules refused to run to zero. Now you know what stopped them. And still, this film led to a Nobel Prize for plastics that conduct. How somebody gets a current through a chain with a gap is a story for Chapter 8.

::: informal (Does this happen to all metals?)
No. Copper has a half-filled band too, and its atoms stay in equal places. In a chain, *one* shift opens a gap for *all* the electrons at the water line at once. In a crystal the waves run in all directions, and a shift that helps some of them does nothing for the others. The springs win. Warmth works against the pairs as well: when the levels above the gap get electrons, the win gets smaller.
:::
