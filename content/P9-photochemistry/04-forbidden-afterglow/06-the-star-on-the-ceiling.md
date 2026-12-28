---
title: The Star on the Ceiling
---

Back to the bedroom. The star has everything against it. The room is warm, the air is full of oxygen, and no molecule in it is frozen in a glass. By the last two sections it should be dark at once. It shines for half an hour.

So something else must be waiting here, and in another way.

## An electron leaves home {#sec:aft-leaves-home}

The green powder in such a star is a *phosphor* (@def:led-phosphor). It is a crystal in which a few atoms of a second element have taken the places of the first. In the powders of today the crystal is often strontium aluminate, and the guests are europium and dysprosium [@eeckhout2010]. The guests that give the light, here europium, are called *centres*.

In a crystal an excited electron has a freedom that it does not have in a molecule. If it gets high enough, it reaches the conduction band (@def:mse-conduction-band), and there it no longer belongs to one atom. It can wander through the whole grain. Most of the electrons soon fall back into a centre and give their light, within a small part of a second. That is the glow while the lamp is on.

But no crystal is perfect. Here an atom is missing, there a strange one sits, and at some of these faults (@def:vac-point-defect) an electron has a lower energy than in the band. It falls in, and it does not have the energy to get out. Such a place is a *trap*.

::: figure fig:aft-trap {fig=p9-04-electron-in-a-trap width=1}
An electron in the crystal of the star. 1: light lifts it from a centre into the conduction band. 2: it wanders and falls into a trap. 3: it waits. 4: a push of heat lifts it back into the band. 5: it finds a centre and gives its light there. A model. How the electron gets from the trap to the centre is still a matter of debate.
:::

::: definition def:aft-light-from-traps (Light from traps) {lean="none: a definition, with nothing to prove"}
**Persistent luminescence**, or light from traps, is light that a solid goes on giving after the lamp is off, because electrons or holes that were caught in traps are set free by heat and then reach a centre that gives light.
:::

Compare this with the frozen tube. There an electron sits in its own molecule, above the empty place, and the way down is forbidden. Here the electron is not above its place at all. It is somewhere else in the crystal, and *no light can come before it has found its way back*. Its spin has nothing to do with the waiting. When it does reach a centre, the light comes quickly.

What sets it free? Heat, and heat only comes in random pushes. You know this situation. An energy that must be paid, and a crowd in which few have it: this is a rate with a barrier, and @law:war-arrhenius describes it. If the electron tries $s$ times in a second and the trap has the depth $E_\mathrm{trap}$, it waits on average for

$$ t \approx \frac{1}{s}\, e^{E_\mathrm{trap}/k_\mathrm{B}T} . $$ {#eq:aft-trap}

::: example ex:aft-trap (A cold room, a warm room, a warm hand)
*The question.* We choose a trap with the depth 0.85 eV and $s = 1.0 \times 10^{12}\ \mathrm{s^{-1}}$, about as often as atoms in a crystal shake. How long does an electron wait at 5 °C, at 25 °C and at 37 °C?

*Guess first.* The absolute temperature grows by only one tenth from the first to the last. Does the time get shorter by one tenth, by one half, or by more?

*Work.* With $k_\mathrm{B} = 8.6173 \times 10^{-5}$ eV/K one has $k_\mathrm{B}T = 0.02397$ eV at 278.15 K. So
$$ t = 10^{-12}\ \mathrm{s} \times e^{\qty{0.85}{}/\qty{0.02397}{}} = 10^{-12}\ \mathrm{s} \times e^{\qty{35.46}{}} \approx 2500\ \mathrm{s} . $$
At 298.15 K the same line gives 230 s, and at 310.15 K it gives 65 s.

*Look back.* From the cold room to the warm hand the time falls by a factor of nearly 40. The depth of the trap stands in an exponent, and there a small change of $T$ is a large one. The numbers belong to one invented trap. A real powder has traps of many depths, from 0.3 to more than 1 eV in the measurements on strontium aluminate [@eeckhout2010].
:::

::: figure fig:aft-cold-warm {fig=p9-04-cold-room-warm-room width=1}
How long an electron waits in a trap, from @eq:aft-trap with $s = 10^{12}\ \mathrm{s^{-1}}$. Three depths, drawn against the temperature. The three dots are the results of @ex:aft-trap. A model.
:::

The many depths explain how a star shines. The shallow traps empty first, so at the beginning the star is bright and fades fast. Then come the deeper ones, each at its own pace, and the light gets weaker and weaker and does not end at a certain moment. A good powder can still be seen after many hours [@eeckhout2010]. Traps that are too shallow lose their electrons while the lamp is still on. Traps that are too deep keep them for years, and at room temperature they give nothing. Geologists use such deep traps. A grain in an old pot has caught electrons since the pot was last hot, and when it is heated in the laboratory, the light tells how many.

## Two tests {#sec:aft-two-tests}

Now you can answer the question of the chapter. You see a late light and want to know which of the two it is. Ask it two questions.

*Warmth.* Traps let go when it gets warmer. So a star that is warmed gets *brighter*, and then it is dark sooner. The number of electrons in the traps is what it is, and heat spends them faster. A cold star does the opposite. It is dim and lasts long. A triplet has nothing stored in this way. Its light has a rate constant that heat does not touch, and heat can only help the rivals. So a molecule that is warmed gets *dimmer*, and its light is over sooner as well.

*Air.* Oxygen can only take the energy of a molecule that it can touch. In a liquid it puts the triplet out. The traps sit inside a grain of a crystal, and no oxygen gets in. The star shines in air for its whole life.

::: figure fig:aft-tests {fig=p9-04-two-tests width=1}
Two questions for a late light. Each test has one answer from a triplet and another from a trap.
:::

Only one of the two is safe by itself. Think of the NPB in its hard plastic. It is a triplet, and yet air does it little harm when the plastic keeps the oxygen away. So the test with air can be deceived, and the one with warmth decides. And in warmth, look at the brightness and not only at the time: both lights get shorter, and only one gets brighter.

There is one light that could fool you here: the late glow of @fig:aft-slow-error, C. It needs a push of heat too, so warmth can make it stronger. It gives itself away by its colour, for it has the colour of the glow.

::: misconception mis:aft-star (A star that glows in the dark phosphoresces like a molecule)
*Why people think so.* Both shine after the lamp is off, and both have the same name in the shop, in the newspaper and in many books.

*What is wrong* (@sec:aft-two-tests). In the molecule the electron is at home, and its spin forbids the last step. In the star the electron is away, in a trap, and it waits for heat. The first is a question of spin and the second a question of depth.

*A test.* A warm star is brighter at first than a cold one that has caught as much light. If the light came from triplets, it could not be.
:::

::: remark
*Three words that sound alike.* A *phosphor* is a solid that turns one light into another, and it needs no afterglow at all. The yellow powder in a white lamp must not have one. *Phosphorescence* is light with a change of spin, and in older books and in shops it is each light that stays. *Phosphorus* is an element, which glows in air in the dark because its vapour reacts with oxygen (@sec:pho-what-glows). All three come from the Greek for "bringer of light", and none of them contains either of the others.
:::

How does the electron get from the trap to the centre? Must it go through the band, or can it step over when the two are close? Which fault is the trap in strontium aluminate, a missing oxygen atom or the dysprosium? In 2010 there were at least four models, and the measurements could not decide between them [@eeckhout2010]. Nine years later the matter was still under discussion [@du2019]. The toy on the ceiling is ahead of the theory.

## Check yourself

::: check chk:aft-which-light
@fig:aft-check-light tells four short stories. For each, say whether the late light comes from triplets, from traps, or from neither.

1. Which of the four are traps?
2. Which is a triplet?
3. One of them is neither. What is it?
:::

::: figure fig:aft-check-light {fig=p9-04-check-which-light width=1}
For @chk:aft-which-light. Four stories about light in the dark.
:::
