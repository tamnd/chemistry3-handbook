---
title: What keeps them apart
---

Points that attract each other fall together. If there were only the pull of @eq:cyc-madelung, a crystal of salt would shrink to nothing and give out energy without end. It does not even shrink when you stand on it. Something pushes back.

## Two clouds that meet {#sec:cyc-two-clouds}

The push begins where the clouds of two ions meet. @fig:cyc-two-clouds-meet has the picture. Both shells are full. When the clouds share a space, their electrons cannot all stay in low states, because each state is taken by two already. Some must go higher, and that costs energy. This is the same push that you know from two helium atoms.

::: figure fig:cyc-two-clouds-meet {fig=i1-02-two-clouds-meet width=1}
Two ions with full shells at three distances. Far apart, nothing but the pull. At the place where they stand in the crystal, the clouds touch. Closer still, the shared part of the clouds costs more than the pull gives. The clouds are drawn, not computed.
:::

A cloud has no sharp edge, and still the push is sudden. A little closer, and it is much stronger. We need a formula that behaves like this. The simplest is a high power of the distance: $B/r^n$, with $n$ somewhere between 5 and 12. This form is a guess of 1918, by Max Born and Alfred Landé, and it was made because one can compute with it [@libretextsbornlande2026]. $B$ says how strong the push is, and $n$ says how sudden.

Then the energy of one mole of the crystal, at any distance $r$ between neighbours, is

$$ E(r) = -\frac{M_\mathrm{A}\,C\,\lvert z_+z_-\rvert}{r} + \frac{B}{r^n}. $$ {#eq:cyc-pull-and-push}

@fig:cyc-pull-and-push draws both parts and their sum. The sum has a valley. That is where the crystal stands.

::: figure fig:cyc-pull-and-push {fig=i1-02-pull-and-push width=1}
The pull, the push and their sum for NaCl, with $n = 8$. The lowest place of the sum lies at 282.0 pm. There the push has the height of one eighth of the pull.
:::

## The energy at the bottom {#sec:cyc-at-the-bottom}

$B$ looks like a nuisance, because we do not know it. But we know something else. X-rays tell where the bottom of the valley is. At the bottom the curve is level, and this one fact is enough to get rid of $B$.

::: derivation der:cyc-born-lande (The energy where the slope is zero) {lean="none: one derivative set to zero, a step of school mathematics"}
Write $A = M_\mathrm{A} C \lvert z_+z_-\rvert$ for short. The slope of $E(r) = -A/r + B/r^n$ is
$$ \frac{\mathrm{d}E}{\mathrm{d}r} = \frac{A}{r^2} - \frac{nB}{r^{n+1}}. $$
At $r = r_0$ it is zero, so
$$ \frac{nB}{r_0^{n+1}} = \frac{A}{r_0^2} \qquad\text{and therefore}\qquad \frac{B}{r_0^n} = \frac1n \cdot \frac{A}{r_0}. $$
The push at the bottom is one $n$-th of the pull. Put this into $E$:
$$ E(r_0) = -\frac{A}{r_0} + \frac1n\cdot\frac{A}{r_0} = -\frac{A}{r_0}\left(1 - \frac1n\right). $$
:::

::: model mod:cyc-born-lande (The estimate of Born and Landé) {lean="none: a model of point charges with a push of one chosen form"}
For a crystal of ions with full shells, the energy that it costs to take one mole apart is
$$ E_\mathrm{latt} = \frac{M_\mathrm{A}\,C\,\lvert z_+z_-\rvert}{r_0}\left(1 - \frac1n\right), \qquad C = \qty{138935}{kJ.pm/mol}. $$ {#eq:cyc-born-lande}
It needs the pattern, the charges, one distance and the exponent $n$.
:::

::: example ex:cyc-born-lande (Salt from one length)
The pattern is rock salt, $M_\mathrm{A} = 1.7476$, and $r_0 = \qty{282.0}{pm}$ [@swanson1953]. The pull is 861.0 kJ/mol. For the exponent take $n = 8$; the next section says why. Then
$$ E_\mathrm{latt} = \qty{861.0}{} \times \left(1 - \tfrac18\right) = \qty{753}{kJ/mol}. $$
The ladder gives 787.4. We are 4.3 percent below it, with one length from an X-ray photograph and no heat at all.
:::

What does the push do, all in all? It takes back one eighth, 108 kJ/mol. The pull and the push are *not* equal at the bottom. Their slopes are. Two people who push a wardrobe from two sides with the same force need not have done the same work.

## How sudden is the push? {#sec:cyc-how-sudden}

Where does the 8 come from? The question is how sudden the push is, and you can ask the crystal: press it. @fig:cyc-exponent-makes-the-wall shows three valleys with their bottom at the same distance, from a soft push to a hard one. The harder the push, the steeper the wall on the left. A crystal in a steep valley gives way less under pressure.

::: figure fig:cyc-exponent-makes-the-wall {fig=i1-02-exponent-makes-the-wall width=0.9 interactive=valley-in-a-crystal}
Three valleys for salt with the exponents 5, 8 and 12. All have their bottom at 282.0 pm. The larger the exponent, the deeper and the narrower the valley.
:::

@fig:cyc-squeeze-for-exponent shows how it is done. For salt the two numbers of the push are fitted to the measured distance and to how much the crystal gives way under pressure [@decker1965].

::: figure fig:cyc-squeeze-for-exponent {fig=i1-02-squeeze-for-exponent width=1}
How a pressed crystal tells the exponent. X-rays measure the distance of the ions while the pressure grows. A drawing without numbers.
:::

For many crystals the result lies near a value that depends only on the electrons of the ion, as in this table [@libretextsursinus2026].

| Ion has the electrons of | Examples | $n$ |
| --- | --- | --: |
| helium | $\ce{Li+}$ | 5 |
| neon | $\ce{Na+}$, $\ce{Mg^2+}$, $\ce{F-}$ | 7 |
| argon | $\ce{K+}$, $\ce{Ca^2+}$, $\ce{Cl-}$ | 9 |
| krypton | $\ce{Rb+}$, $\ce{Br-}$ | 10 |
| xenon | $\ce{Cs+}$, $\ce{I-}$ | 12 |

It is a custom to take the mean of the two ions: for $\ce{NaCl}$ it is $(7 + 9)/2 = 8$. The same source lists 9.1 from an experiment. Does it matter? With $n = 7$, 8 and 9 the energy is 738, 753 and 765 kJ/mol. An error of one whole unit in $n$ moves the result by less than 2 percent. The pull does the work, and $n$ only trims it.

## Thirteen salts on one line {#sec:cyc-test-the-model}

One good result can be luck. @fig:cyc-ladder-against-balls compares the two numbers for thirteen salts of lithium, sodium, potassium and rubidium. The ladder comes from heat and light. The estimate comes from X-rays and charges. Neither knows of the other. The table has ten of the thirteen, without those of rubidium.

::: figure fig:cyc-ladder-against-balls {fig=i1-02-ladder-against-balls width=0.9}
The lattice enthalpy from the ladder against the estimate of Born and Landé. On the thin line both would be equal. All points lie a little to one side of it. Data: [@wagman1982; @swanson1953; @swanson1953a; @swanson1954; @swanson1955; @swanson1957].
:::

| Salt | $r_0$ (pm) | Ladder | Estimate | Difference |
| --- | --: | --: | --: | --: |
| LiF | 201.4 | 1046 | 1005 | −4.0 % |
| LiCl | 257.0 | 861 | 810 | −6.0 % |
| NaF | 231.7 | 928 | 898 | −3.2 % |
| NaCl | 282.0 | 787 | 753 | −4.3 % |
| NaBr | 298.9 | 751 | 717 | −4.6 % |
| NaI | 323.6 | 700 | 671 | −4.1 % |
| KF | 267.4 | 826 | 795 | −3.8 % |
| KCl | 314.7 | 718 | 686 | −4.5 % |
| KBr | 330.0 | 689 | 658 | −4.5 % |
| KI | 353.3 | 645 | 622 | −3.6 % |

The points stand in a row, and that is a strong sign. These crystals are held by charges, in the main. If an ion of salt were half an ion, with half a charge, the pull would be a quarter of what we compute.

But look at the last column too. Every salt is short by 3 to 6 percent, and always on the same side. Such a one-sided error is not chance. Something small is missing that also pulls. Part of it is known: all clouds lean together a little, as in @sec:clouds-that-lean, and our formula has no term for this. And an energy at rest is not the same as an enthalpy at 25 °C. For salt this last difference is only a few kJ/mol.

::: remark rem:cyc-ladder-backwards (A step that only a crystal can measure)
You can also run the machine backwards. If you trust the estimate for the crystal, the ladder gives you a step that nobody can measure. Two electrons on one oxygen atom are such a case: the free ion $\ce{O^2-}$ throws one of them out (@sec:pul-second-electron). For $\ce{MgO}$, $\ce{CaO}$ and $\ce{SrO}$ the estimate and the ladder together put the free $\ce{O^2-}$ at 1002, 972 and 939 kJ/mol above oxygen gas. Taking the ion $\ce{O-}$ from 102 up to there costs about 840 to 900. The published values that P1 quotes are 744 and 844. Our result is less sure than its three digits look: with an exponent larger by 2 it moves by 80 to 150.
:::

::: figure fig:cyc-check-slope-zero {fig=i1-02-check-slope-zero width=0.8}
For the check: the energy of a crystal against the distance of its neighbours, with four marked points.
:::

::: check chk:what-keeps-them-apart
1. At which of the four points in @fig:cyc-check-slope-zero does the crystal stand when nobody presses it? At which one when somebody presses hard? What happens at the point far on the right, if you let go?
2. A classmate says: "At the bottom the pull and the push are equal, so the energy there is zero." What do you answer?
3. Compute the estimate for a crystal like $\ce{NaCl}$ with $r_0 = \qty{300}{pm}$ and $n = 10$.
4. In @eq:cyc-born-lande let $n$ become extremely large. What picture of the ions does this describe, and what becomes of the factor in brackets?
:::

The estimate needs four things, and one of them is a photograph with X-rays. For a salt that nobody has made there is no photograph. Could we do without it?
