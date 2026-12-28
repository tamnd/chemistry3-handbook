---
title: Two Colours on a String
---

::: figure fig:rul-three-views {fig=p9-07-three-views-a-jump width=1}
Three views of a jump. What you see: light of one colour goes in, and two colours come out. What is there: two molecules near each other, and the lift goes from one to the other. What we write: two energy maps side by side. One molecule goes down while the other goes up.
:::

Give the two dyes names. The one that takes our light is the *giver*. The other one is the *taker*. In papers you find the words *donor* and *acceptor*, and they are the same two. The star of an excited molecule stands beside its letter, so the event of this chapter is

$$ \mathrm{G}^* + \mathrm{T} \longrightarrow \mathrm{G} + \mathrm{T}^* . $$

Read it slowly. The giver was excited, and afterwards it is at rest. The taker was at rest, and afterwards it is excited. No atom has moved from one to the other, and no electron has either. *Only the energy has changed its place.* What the taker does then is its own affair. It may glow, it may warm the water, it may react.

## Three signs {#sec:rul-three-signs}

How do you know that this has happened? Think of the room with doors in @sec:jab-three-doors. The excited giver has some ways out. A taker in the neighbourhood opens one more door. Three things follow, and each of them can be measured.

::: figure fig:rul-three-signs {fig=p9-07-three-signs width=1}
The three signs, for a pair in which one half of the energy jumps. On the left the glow of the giver has fallen to a half, and the glow of the taker has appeared beside it. On the right the giver decays twice as fast. Computed from the open spectra of two proteins [@fpbasespectra2026] and a lifetime of 4.0 ns. A model.
:::

1. **The giver gets dimmer.** A part of the molecules leaves through the new door, and these give no light of the giver's colour.
2. **The taker shines.** It glows under a light that it does not take by itself.
3. **The giver gets quicker.** Its lifetime is shorter, because one more rate constant stands in the sum.

The first and the third sign carry the same number. Let $k_\mathrm{T}$ be the rate constant of the jump, and let $\tau_0$ be the lifetime of the giver without a taker. All the ways out that it had before are in $1/\tau_0$. We write $\Phi_\mathrm{T}$ for the *share that jumps*. (Papers write $E$ for it and say "efficiency". Here $E$ is an energy, and a share is a $\Phi$, as in the whole volume.)

::: derivation der:rul-signs (The share from a glow or from a lifetime) {lean="none: two divisions"}
**Step 1. The share.** The jump is one way out beside the others:
$$ \Phi_\mathrm{T} = \frac{k_\mathrm{T}}{1/\tau_0 + k_\mathrm{T}} . $$ {#eq:rul-share-of-rates}

**Step 2. The lifetime.** With the taker the lifetime is $\tau = 1/(1/\tau_0 + k_\mathrm{T})$. So $\tau/\tau_0 = (1/\tau_0)/(1/\tau_0 + k_\mathrm{T})$. This is the share that does *not* jump, and
$$ \Phi_\mathrm{T} = 1 - \frac{\tau}{\tau_0} . $$ {#eq:rul-share-of-lifetimes}

**Step 3. The glow.** The rate constant of the glow is the same with and without a taker. So the yield of the glow falls by the same factor as the lifetime (@der:jab-shares). With the glow $F$ and the glow $F_0$ without a taker,
$$ \Phi_\mathrm{T} = 1 - \frac{F}{F_0} . $$ {#eq:rul-share-of-glows}

**Check.** Without a taker $k_\mathrm{T} = 0$. Then $\tau = \tau_0$, $F = F_0$, and the share is zero.
:::

The two formulas look like twins, but one of them is easier to spoil. For @eq:rul-share-of-glows you need two samples with the *same amount* of giver, the same lamp and the same place. If a few givers got lost on the way, their glow is missing, and you take it for a jump. A lifetime does not ask how many molecules there are.

And the taker's glow? It is the best witness that energy *arrived*. But it can be fooled too. The taker may catch a little of the lamp's light by itself, and the red end of the giver's glow falls into the window where you count the taker. Careful people measure each dye without the other and take both parts away.

::: example ex:rul-share-from-lifetime (One tube, two ways)
*The question.* The giver by itself has a lifetime of 4.0 ns and gives 1000 counts. On the string with the taker it gives 440 counts, and its lifetime is 1.8 ns. Which share jumps? (The numbers are invented.)

*From the glow.* $1 - 440/1000 = 0.56$.

*From the lifetime.* $1 - 1.8/4.0 = 0.55$.

*Look back.* The two agree. This is a good sign, because a mistake in the amount would spoil only the first one. The rate constant of the jump is $1/1.8 - 1/4.0 = 0.31\ \mathrm{ns^{-1}}$. It is a little larger than all the other ways together, $0.25\ \mathrm{ns^{-1}}$, as it should be for a share above one half.
:::

::: figure fig:rul-check-jump {fig=p9-07-check-is-it-a-jump width=1}
For @chk:rul-is-it-a-jump. Three flasks with the same giver, each compared with the giver by itself. Invented numbers.
:::

::: check chk:rul-is-it-a-jump
In each flask of @fig:rul-check-jump a second substance was added to the giver.

1. In which flask do all three signs agree?
2. What may have happened in flask A? The lifetime tells you.
3. In flask C the giver has lost something on a new way. Can you say that the energy went to the second substance?
:::

## No photon between {#sec:rul-no-photon}

Many people tell this story with a flying photon: the giver glows, and the taker swallows the light. It is a good story, and in a deep flask with much dye it even happens. But on the string it is wrong. Here are two reasons.

::: figure fig:rul-no-photon {fig=p9-07-no-photon-between width=1}
Two stories about one pair. Above, a photon leaves the giver and is caught later. Then the giver knows nothing of the taker and lives as long as before. Below, the energy goes over in one step, and the giver gets one more way out. The measured lifetimes decide for the lower story.
:::

*The lifetime.* If a photon left the giver, the giver had already taken its usual door. What happens to the photon later cannot reach back and make the giver quicker. But the giver *is* quicker. So the taker must act on the giver before anything has left it.

*The size of the target.* The second reason is a sum.

::: example ex:rul-target (Could the taker catch a photon?)
*The question.* The protein mVenus has the coefficient $\epsilon = 104{,}000\ \mathrm{L/(mol\,cm)}$ at the top of its band [@fpbasemvenus2026]. It stands 5.85 nm from a giver that sends photons into all directions. Which share of them does it catch?

*The target.* The coefficient belongs to a cross-section (@def:wlt-cross-section), the area with which one molecule catches light:
$$ \sigma = \frac{2303\,\epsilon}{N_\mathrm{A}} = \frac{2303 \times \qty{104000}{}}{\qty{6.022}{} \times 10^{23}}\ \mathrm{cm^2} = \qty{4.0}{} \times 10^{-16}\ \mathrm{cm^2} = \qty{0.040}{}\ \mathrm{nm^2} . $$

*The sphere.* The photons spread over a sphere with the area $4\pi r^2 = 4\pi \times (5.85\ \mathrm{nm})^2 = 430\ \mathrm{nm^2}$.

*The share.* $0.040/430 = 9 \times 10^{-5}$, about one photon in ten thousand.

*Look back.* We were generous, for we took the best wavelength for all photons. In truth it is less. At this same distance one half of the energy goes over, as you will see in Section 3. That is five thousand times more than flying photons could bring.
:::

So nothing is thrown and caught. But then how can two molecules that do not touch know of each other at all? The giver has something that reaches out of it. The next section tells what it is.
