---
title: Acids as a Ruler
---

You want to measure the pull of a guest. The straight way would be to look at the electrons and see where they go. Nobody can read that off a molecule in a flask. So take a reaction that feels the pull, let it run to its balance, and use the balance as a scale. Hammett chose the simplest one he could find: an acid gives a proton to water.

## Ten acids {#sec:ham-ten-acids}

*Benzoic acid* is a ring with a COOH group. A little of it gives its proton to water, and an ion with a minus is left. Now put a guest on the ring. If the guest pulls electrons, it helps to carry the minus, and the acid is stronger. If it pushes electrons, the acid is weaker. The strength is a number that people have measured many times and with great care. That makes it a good ruler.

Here are the constants of ten such acids with a guest, and of the plain one, in water at 25 °C [@roberts1977]. They are small, so the table gives them times $10^5$.

| Guest | $10^5 K_\mathrm{a}$, guest in *meta* | $10^5 K_\mathrm{a}$, guest in *para* |
| ------ | ------- | ------- |
| none | 6.27 | 6.27 |
| $\ce{OCH3}$ | 8.17 | 3.38 |
| $\ce{CH3}$ | 5.35 | 4.24 |
| $\ce{F}$ | 13.6 | 7.22 |
| $\ce{Cl}$ | 14.8 | 10.5 |
| $\ce{NO2}$ | 32.1 | 37.0 |

The strongest acid of the table is eleven times as strong as the weakest. All of them are weak acids, and all of them do the same thing. The guests decide only how much.

::: figure fig:ham-ten-acids {fig=o3-07-ten-acids-in-order width=1}
The acids of the table on one line. The same distance is the same factor everywhere. The tall mark is benzoic acid itself.
:::

@fig:ham-ten-acids has them on one line. Look at the methoxy group, $\ce{OCH3}$. In the *meta* place it makes the acid stronger, and in the *para* place it makes it weaker. The same guest pulls from one chair and pushes from the next. We come back to this.

## A number for a guest {#sec:ham-sigma}

A factor of five upwards and a factor of five downwards should count the same. So we take the logarithm, as always when factors matter.

::: definition def:ham-sigma (Substituent constant) {lean="none: a definition, with nothing to prove"}
The **substituent constant** σ of a guest is
$$\sigma = \lg\frac{K_\mathrm{a}(\text{benzoic acid with the guest})}{K_\mathrm{a}(\text{benzoic acid})},$$ {#eq:ham-sigma}
measured in water at 25 °C. It has one value for the *meta* place, $\sigma_m$, and another one for the *para* place, $\sigma_p$. Hydrogen has $\sigma = 0$.
:::

A guest that pulls has a positive σ. A guest that pushes has a negative one. The sign is the one of the *acid strength*, so remember the sentence "plus means a stronger acid", and you will not mix it up.

The letter σ has two other jobs in this book. It is the name of a kind of bond, and in F3 it is the spread of a set of measurements. In this chapter it is always the number of a guest. An error is written with ±.

::: example ex:ham-sigma-nitro
**The nitro group.** *Benzoic acid has $10^5 K_\mathrm{a} = 6.27$, and 4-nitrobenzoic acid has 37.0. What is $\sigma_p$ of the nitro group? How large is this effect as an energy?*

*Solution.* $\sigma_p = \lg(37.0/6.27) = \lg 5.90 = 0.77$. A step of one in the logarithm is worth $RT\ln 10 = 5.71$ kJ/mol at 25 °C, so the minus of the acid lies $0.77 \times 5.71 = 4.4$ kJ/mol lower than without the guest.

*Check.* The nitro group pulls, so the sign must be plus. And 4.4 kJ/mol is about a fifth of a hydrogen bond in water. Such small energies move a balance by a factor of six.
:::

The tables of the textbooks have more guests than ours, and their numbers can differ from yours by 0.01, because their acids were measured again or were averaged. The table below is from the same book as the acids [@roberts1977]. For bromine the numbers are from a general article that has them from Hammett's paper of 1937 [@wikipediahammett2026]. We did not see that paper. But a modern list of acids gives 4.204 for the p$K_\mathrm{a}$ of benzoic acid and 3.813 and 3.963 for the two bromo acids [@iupac2026], and from these you get +0.39 and +0.24. For the cyano group, $\ce{CN}$, we computed σ from three acids at 30 °C in the same book: $10^5 K_\mathrm{a}$ is 6.76 without a guest, 25.1 with *meta* and 28.2 with *para* cyano [@roberts1977].

| Guest | $\sigma_m$ | $\sigma_p$ | Guest | $\sigma_m$ | $\sigma_p$ |
| ------ | ---- | ---- | ------ | ---- | ---- |
| $\ce{NH2}$ | −0.16 | −0.66 | $\ce{F}$ | +0.34 | +0.06 |
| $\ce{OH}$ | +0.12 | −0.37 | $\ce{Cl}$ | +0.37 | +0.23 |
| $\ce{OCH3}$ | +0.12 | −0.27 | $\ce{Br}$ | +0.39 | +0.23 |
| $\ce{CH3}$ | −0.07 | −0.17 | $\ce{COCH3}$ | +0.38 | +0.50 |
| $\ce{Si(CH3)3}$ | −0.04 | −0.07 | $\ce{CF3}$ | +0.43 | +0.54 |
| $\ce{H}$ | 0 | 0 | $\ce{NO2}$ | +0.71 | +0.78 |
| $\ce{CN}$ | +0.57 | +0.62 | | | |

::: figure fig:ham-sigma-ruler {fig=o3-07-sigma-ruler width=1}
The ruler. *Meta* guests stand above the line and *para* guests below it. A thin line leads from each guest to its place.
:::

## The same guest in two chairs {#sec:ham-two-chairs}

@fig:ham-sigma-ruler shows it in one look: many guests have two places that lie far apart. The two places of methoxy even lie on the two sides of zero. How can one group pull from *meta* and push from *para*?

::: figure fig:ham-meta-para {fig=o3-07-why-meta-and-para-differ width=1}
Two roads from a guest to the acid group. Above, the pull along the bonds and through the space: it works from both places. Below, a pair of the oxygen atom spreads over the ring: it makes the carbon atoms *ortho* and *para* to the guest richer, and the *meta* atoms not.
:::

There are two roads (@fig:ham-meta-para).

1. **The pull along the bonds and through space.** Oxygen holds electrons more tightly than carbon does. So the carbon atom beside it is a little poor, and the next one a little less so. This is the inductive effect (@def:whe-inductive-effect). A part of the pull does not even follow the bonds. The guest is a small dipole, and its field goes straight through the space to the acid group. The road is open from both places, and it is a little shorter from *meta*.
2. **The spread over the ring.** The oxygen atom of the methoxy group has pairs that stand beside the π cloud of the ring. A pair can move into the ring. When you draw the arrows, the minus lands on the carbon atoms *ortho* and *para* to the guest, and never on the *meta* ones. So this road ends beside the COOH group only when the guest is in *para*.

Methoxy pulls along the first road and pushes along the second. From the *meta* place you see the pull: +0.12. From the *para* place you see the sum, and the push wins: −0.27. Fluorine is the same story with other weights. It pulls more and pushes less, and in *para* the two nearly cancel: +0.06. A nitro group pulls along both roads.

How do we know that the first road is there at all, without the ring? People have tested it. They took acids and esters in which the ring is replaced by a stiff cage with no π cloud. The guest sits at one end and the acid group at the other. The pull arrives there as well, and it is nearly as large as through a ring [@wikipediahammett2026]. So the π cloud is not the main road for a guest that pulls. A clean model that explains each number does not exist. For this chapter it is enough that the guest has a number, and that someone has measured it.

## The guest next door {#sec:ham-next-door}

What about *ortho*, the place beside the acid group? The acid is easily measured. But the guest now stands so near that it pushes the COOH group out of the plane of the ring, gets in the way of water molecules, or holds the proton with a hydrogen bond of its own.

::: figure fig:ham-no-ortho {fig=o3-07-no-sigma-for-ortho width=1}
Three times the same guest, a nitro group, drawn with the real sizes of the atoms. In *para* and *meta* it is out of reach. In *ortho* it touches the acid group.
:::

These things have nothing to do with the electrons of the ring, and in another reaction they weigh differently. So *ortho* guests get no σ. This is not a gap in the table. It is what makes the table useful: each number in it stands for electrons and for little else. In the problems you meet four *ortho* esters and see what happens when somebody forgets this (@exr:ham-ortho-leaves).

::: figure fig:ham-check-sign {fig=o3-07-check-sign-of-sigma width=1}
Four guests for @chk:ham-signs. Which numbers are positive?
:::

::: check chk:ham-signs
1. Give the sign of σ for each guest in @fig:ham-check-sign, without looking at the table.
2. The trimethylammonium group, $\ce{N(CH3)3^+}$, has $\sigma_m = +0.88$ and $\sigma_p = +0.82$. Why is it larger in *meta*, although the nitro group is larger in *para*?
3. An acid with a guest has a p$K_\mathrm{a}$ of 4.50, and benzoic acid has 4.20. What is σ of the guest?
4. Somebody measures the ten acids again, in a mixture of water and alcohol. He finds that the strongest is now twenty times as strong as the weakest, and not eleven times. Has σ changed?
:::
