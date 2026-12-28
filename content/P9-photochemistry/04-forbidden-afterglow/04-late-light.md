---
title: Late Light
---

You now have a molecule in T₁. It holds the energy of a photon, all its doors are nearly shut, and it waits. In the end one of two things happens. Either the energy goes as heat, or it goes as light, late.

::: definition def:aft-phosphorescence (Phosphorescence) {lean="none: a definition, with nothing to prove"}
**Phosphorescence** is light that a molecule gives out when it goes from one electronic state to a lower one with another total spin, in most cases from T₁ to S₀.
:::

Read the definition again and look for the word "long". It is not there. The complex of ruthenium gives phosphorescence, and it is over in a microsecond. We often say *afterglow* for the kind that one can see. But what makes this light different is the *spin* and not the time.

## Two bands and two clocks {#sec:aft-two-clocks}

::: figure fig:aft-two-bands {fig=p9-04-glow-and-afterglow width=1}
Glow and afterglow of one molecule. Left: the glow lies near the violet end, the afterglow lies to the red of it. Right: how both fade after a flash, on a scale of powers of ten for the time. Sketch, not measured. The sizes of the lifetimes are those of the text.
:::

Two marks tell the two lights of one molecule apart. The afterglow is *redder*, because T₁ lies lower (@ex:aft-gap-in-colours). And it is *later*. The second mark gives chemists a useful trick. They let the lamp flash, they keep the camera shut for a thousandth of a second, and then they open it. By now a million lifetimes of the glow have passed, and not one photon of it is left. All that comes in belongs to a triplet. In this way one finds an afterglow even when it is far weaker than the glow [@reineke2013].

::: misconception mis:aft-slow-fluorescence (Phosphorescence is slow fluorescence)
*Why people think so.* One sees a light that goes on after the lamp is off. The one difference that the eye can find is the time.

*What is wrong* (@sec:aft-two-clocks). The two lights start from two different states. The one from T₁ has another colour, and a spin must turn. The time is only what follows from it.

*A test.* There is a real slow fluorescence. If a molecule in T₁ gets back up to S₁ and glows from there, the light is late, and it has the colour of the *glow*. So take the spectrum of the late light. A new band to the red says phosphorescence. The old band, late, says that something has climbed.
:::

::: figure fig:aft-slow-error {fig=p9-04-error-slow-fluorescence width=1}
Three lights of one molecule. A: glow, from S₁, quick. B: afterglow, from T₁, late and redder. C: late glow. The molecule was in T₁ and has got back to S₁, so the light is late and has the colour of A.
:::

## Two shares in a row {#sec:aft-two-shares}

How many of a hundred photons come back as late light? The molecule must win two races, one after the other. First it must get from S₁ to T₁. Then it must leave T₁ with light. A share of a share is a product:

$$ \Phi_\mathrm{ph} = \Phi_\mathrm{isc} \times \frac{k_\mathrm{ph}}{k_\mathrm{ph} + k_\mathrm{nr}}, \qquad \tau_\mathrm{T} = \frac{1}{k_\mathrm{ph} + k_\mathrm{nr}} . $$ {#eq:aft-late-yield}

Here $\Phi_\mathrm{isc}$ is the share that gets to T₁. $k_\mathrm{ph}$ is the rate constant for light from T₁, and $k_\mathrm{nr}$ is the one for all ways out of T₁ without light. The formula holds when nothing comes back from T₁ to S₁ and every loss is of first order.

::: example ex:aft-warm-and-cold (The same molecule, warm and frozen)
*The question.* In a molecule that we invent, 0.80 of the excited molecules become triplets. The light from T₁ has $k_\mathrm{ph} = 0.50\ \mathrm{s^{-1}}$. In a warm liquid the ways without light have $k_\mathrm{nr} = 1.0 \times 10^{4}\ \mathrm{s^{-1}}$, in a frozen glass 0.30 s⁻¹. How much late light is there in both, and how long does it last?

*Guess first.* In the liquid the loss is 20,000 times faster than the light. Hardly anything will be left.

*Work.* Warm:
$$ \Phi_\mathrm{ph} = \qty{0.80}{} \times \frac{\qty{0.50}{}}{\qty{1.0}{} \times 10^{4}} = \qty{4.0}{} \times 10^{-5}, \qquad \tau_\mathrm{T} = \qty{1.0}{} \times 10^{-4}\ \mathrm{s} . $$
Frozen:
$$ \Phi_\mathrm{ph} = \qty{0.80}{} \times \frac{\qty{0.50}{}}{\qty{0.80}{}} = \qty{0.50}{}, \qquad \tau_\mathrm{T} = \frac{1}{\qty{0.80}{}\ \mathrm{s^{-1}}} = \qty{1.25}{}\ \mathrm{s} . $$

*Look back.* Nothing has changed for the light itself. Its rate constant is the same in both. The cold has only taken the rival away. In the liquid one photon of 25,000 comes back late, within a tenth of a millisecond, and no eye sees it.
:::

## Why cold, stiff and without air? {#sec:aft-why-frozen}

The numbers of the example were invented, but not out of nothing. For organic molecules at room temperature the losses from T₁ have rate constants from $10^{2}$ to $10^{6}\ \mathrm{s^{-1}}$, and the light has at most $10^{2}$ [@reineke2013]. The light loses. So whoever wants to see it has to slow the rivals down. Who are they?

*The molecule itself.* It bends, twists and shakes, and in some of these moments the energy of the cloud slips into the atoms. In the cold it moves less, and a stiff, flat molecule with many rings moves less than a loose one.

*The neighbours.* In a liquid something bumps into the molecule all the time. In the long life of a triplet there are more bumps than anybody can imagine: a billion in a millisecond. If only one bump in a million takes the energy away, the triplet is lost. In a frozen glass the neighbours stand still.

*The air.* One kind of neighbour is worse than all others, and it is dissolved in nearly every liquid. It has the next section for itself.

::: figure fig:aft-why-frozen {fig=p9-04-why-frozen width=1}
The same excited molecule in a liquid and in a frozen glass. In the liquid the neighbours come and go, and one of them will take the energy. In the glass each one has its place. A drawing, not to scale.
:::

So the recipe in many books, "phosphorescence needs low temperature", is only half right. It needs *stillness*. The NPB of the last section shone for 400 ms at room temperature, for it sat in a hard plastic. Other flat molecules shine for seconds in a warm solid [@bhattacharjee2021]. Cold is one way to stillness, and stiffness is another.

::: figure fig:aft-air {fig=p9-04-air-comes-in width=1}
What oxygen does to the late light of a triplet that lives for 1 ms without it, computed for a solution in water. The dashed line marks water that has stood in air. A model with one encounter in nine that takes the energy, as in @exr:aft-glass-of-water.
:::

## Check yourself

::: check chk:aft-late-yield
@fig:aft-check-yield shows two races as streams. Of 100 molecules in S₁, 60 go to T₁. Of those in T₁, one in four gives light.

1. What is the yield of the late light?
2. A chemist wants more late light. He may double the share at the first fork, or double the share at the second. Which is possible, and which gives more?
3. Air gets in, and three of four triplets that would have given light now lose their energy to it. What is the yield now? Has the glow from S₁ changed much?
:::

::: figure fig:aft-check-yield {fig=p9-04-check-yield-of-late-light width=1}
For @chk:aft-late-yield. The widths of the streams are drawn to scale.
:::
