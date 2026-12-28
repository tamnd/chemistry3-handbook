---
title: A Door That Is Nearly Shut
---

In 1933 Jabłoński said that a molecule can get stuck on a level below the one where it arrives. He did not say what kind of level it is. The question stayed open for years. In the 1940s Gilbert Lewis and his group in Berkeley worked on it. This was the man who had once drawn the shared pair. They concluded that the low level is the triplet, and they looked for a proof. A triplet has two spins that point the same way, so it must feel a magnet, and a singlet does not. Lewis put a glowing glass into a magnetic field, and it answered as it should [@wikipediaisc2026].

So a molecule in T₁ has to turn a spin to come home. Why does it take so long?

## A rule that leaks {#sec:aft-leak}

Light is an electric field that swings. It pulls at the charge of an electron and moves the cloud to and fro. It does nothing to the spin. So light does not turn a singlet into a triplet or a triplet into a singlet. This is the selection rule for the spin, and the way T₁ to S₀ is *forbidden*.

You know by now what this word means and what it does not mean. A rule is a zero in a model (@sec:jmp-keep). The model here says that the spin has nothing to do with the way in which the electron moves. That is nearly true. But an electron that runs around a charged nucleus feels a magnetic field, for from its place the nucleus runs around *it*. The spin is a small magnet, and it feels this field. This is the spin-orbit coupling of @sec:jmp-inner-magnet.

The coupling does something to the two states. A state that we call T₁ is not a pure triplet. It has a small part of a singlet in it, and a state that we call S₁ has a small part of a triplet. Through this small part the molecule gets out.

::: figure fig:aft-door {fig=p9-04-door-with-a-gap width=1}
Three doors. Open: a jump between two singlets. Shut: what the pure rule says about a change of spin. Nearly shut: what real molecules have, a small gap that the spin-orbit coupling holds open. The numbers under the doors are rate constants for light [@reineke2013].
:::

How small is the gap in the door? Compare two rate constants for light. For the glow S₁ to S₀ of organic molecules it is $10^{6}$ to $10^{9}\ \mathrm{s^{-1}}$. For the light from T₁ to S₀ it is $10^{-1}$ to $10^{2}\ \mathrm{s^{-1}}$, if there are only light atoms in the molecule [@reineke2013]. The rule makes the light about ten million times slower. It does not make it zero. *The door is not shut. It is nearly shut, and what lies behind it is time.*

::: misconception mis:aft-never (Forbidden means that it never happens)
*Why people think so.* In daily life a forbidden thing is a thing that one must not do, and the word suggests a wall.

*What is wrong* (@sec:aft-leak). In spectroscopy the word is about a model: "the transition dipole is zero if the spin has nothing to do with the orbit." In a real molecule the spin has a little to do with it.

*A test.* If forbidden meant never, no triplet would ever give light, and the frozen tube in the opening picture would stay dark. It shines.
:::

## Sideways, with a new spin {#sec:aft-sideways}

Now go one step back in the story. The molecule has taken a photon, and a photon does not turn a spin. So it is in S₁. How does it get to T₁ at all?

It goes through the same gap in the door, but without light.

::: definition def:aft-intersystem-crossing (Intersystem crossing) {lean="none: a definition, with nothing to prove"}
In **intersystem crossing** a molecule goes from a state with one total spin to a state with another one, for example from S₁ to T₁, and no light comes out. In the moment of the step its energy stays the same.
:::

The long name comes from old spectra, where the singlets and the triplets of an atom were seen as two separate *systems* of lines. In this book we often say *change of spin*.

::: figure fig:aft-sideways {fig=p9-04-sideways-arrow width=1}
From S₁ to T₁. The dashed arrow goes to the side and not down: T₁ has a high rung at the height of S₁. After it come the small steps of vibrational relaxation, and the gap between the two states ends as heat in the neighbours.
:::

Look at @fig:aft-sideways and compare it with internal conversion (@def:jab-internal-conversion). Both steps have no light. Both go sideways, at the same height, and the atoms and the neighbours take the energy afterwards. The only difference is the spin. In internal conversion it stays, and here it turns.

Is the step slow? Compared with its sister, yes. Compared with other things, it depends. In a ring molecule without heavy atoms it may take many nanoseconds. In benzophenone, two rings on a carbon that also holds an oxygen, its rate constant is about $10^{11}\ \mathrm{s^{-1}}$, and nearly every molecule becomes a triplet [@reineke2013]. A door that is "nearly shut" can let everybody through in ten picoseconds. How?

## Slow, and first all the same {#sec:aft-slow-first}

Because slow and fast are not what counts. In Chapter 2 you saw a room with three doors, and the share of each door was its rate constant divided by the sum (@eq:jab-shares). A narrow door gets most of the people if the other doors are narrower still.

::: example ex:aft-slow-can-win (A forbidden way that wins)
*The question.* The dye of @ex:jab-three-ways has $k_\mathrm{f} = 2 \times 10^{8}$, $k_\mathrm{isc} = 1 \times 10^{7}$ and $k_\mathrm{ic} = 3 \times 10^{8}\ \mathrm{s^{-1}}$, and 2 of a hundred molecules become triplets. Now take a dye in which the two last numbers have changed places: $k_\mathrm{ic} = 1 \times 10^{7}$ and $k_\mathrm{isc} = 3 \times 10^{8}\ \mathrm{s^{-1}}$. How many become triplets?

*Guess first.* The glow has 2 parts, the change of spin has 3, and the third way hardly counts. So a little more than half should end in T₁.

*Work.* The sum is $(2 + 0.1 + 3) \times 10^{8} = 5.1 \times 10^{8}\ \mathrm{s^{-1}}$, as before. The share of the change of spin is
$$ \Phi_\mathrm{isc} = \frac{3 \times 10^{8}}{\qty{5.1}{} \times 10^{8}} = \qty{0.59}{} . $$
The glow keeps 0.39, and 0.02 are lost without light. S₁ lives for $1/(5.1 \times 10^{8}\ \mathrm{s^{-1}}) = 1.96$ ns, as before.

*Look back.* The way is forbidden, and still six molecules of ten take it. In this dye a change of spin takes 3.3 ns if nothing else happens. That is an age for a molecule that shakes about a hundred thousand times in this time. But its rivals need 5 ns and 100 ns.
:::

::: figure fig:aft-slow-but-first {fig=p9-04-slow-but-still-first width=1 interactive=slow-but-still-first}
Four molecules with the same glow and the same loss as in @ex:aft-slow-can-win. Only the change of spin is different: $10^{6}$, $10^{8}$, $3 \times 10^{8}$ and $10^{10}\ \mathrm{s^{-1}}$. The widths of the streams are the shares. On the web page you move the rate constant with a slider. A model.
:::

So the word *forbidden* tells you nothing about the end of a race. You must know the other runners.

## Why it stays there {#sec:aft-why-wait}

In T₁ the same leak has to serve once more, for S₀ is a singlet. And now the rivals are all slow.

- *Light from T₁* needs the leak: $10^{-1}$ to $10^{2}\ \mathrm{s^{-1}}$.
- *The way without light* needs the leak, too. In addition it has to pay a large sum of energy into the atoms at once, for T₁ is far above S₀, and you saw in @sec:jab-gap how slow this gets.
- *Back to S₁* needs a climb over the gap of the first section.

Every way out is slow. So the molecule waits for milliseconds or seconds, although it holds more energy than a match flame could give it. *It does not stay because it is stable. It stays because all its doors are nearly shut.*

## Check yourself

::: check chk:aft-forbidden
@fig:aft-check-forbidden has a table with seven ways on the map.

1. For which of them must a spin turn?
2. Which of these are also ways with light?
3. In the light of an ordinary lamp a solution takes up photons for S₀ to S₁ and hardly any for S₀ to T₁. Why?
4. A friend says: "The change of spin in benzophenone cannot be forbidden, it is much too fast." What do you answer?
:::

::: figure fig:aft-check-forbidden {fig=p9-04-check-forbidden width=1}
For @chk:aft-forbidden. Seven ways between the states of a molecule.
:::
