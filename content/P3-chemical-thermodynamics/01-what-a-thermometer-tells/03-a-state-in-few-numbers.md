---
title: A state in few numbers
---

"The water is hot." Which water? The water in the cup, or the water in the pipe as well? And does the cup belong to it? If you count energy without saying where the counting stops, you can get any result. So we begin with a line.

## Draw the border first {#sec:zer-a-state-in-few-numbers}

The [system]{.idx} is the part of the world that we study. Everything else is the surroundings, and between them runs the border. P2 did this in @sec:hea-border, and you know it from there. The border is a decision and not a thing. In @fig:zer-border-of-a-cup you see one cup of tea with three borders, and all of them are allowed.

Which border is the best? The one that makes your question easy. If you want to know how fast the tea cools, take the tea. If you want to know how much warmer the room gets, take the cup with the tea. If you take the whole room with closed walls, nothing crosses, and the energy inside does not change at all.

Three things can cross a border: matter, heat and work. We sort systems by what the border lets through.

| Kind of system | Matter | Energy | An example |
| --- | --- | --- | --- |
| [open]{.idx} | yes | yes | tea in an open cup: water leaves as vapour |
| [closed]{.idx} | no | yes | water in a bottle with a cap |
| [isolated]{.idx} | no | no | soup in a good vacuum flask, for a short time |

No real border is perfect. A vacuum flask lets a little heat through, and after a day the soup is cold. For an hour you may call it isolated. This is how we use the three words: they say what we may leave out for the time that matters.

::: figure fig:zer-border-of-a-cup {fig=p3-01-border-of-a-cup width=1}
One cup of hot tea and three borders. The energy that leaves the system is different each time. An arrow out of the tea into the cup crosses the first border and does not cross the second.
:::

Note that "closed" is a word about matter. A closed bottle in the sun gets warm.

::: figure fig:zer-open-closed-isolated {fig=p3-01-open-closed-isolated width=1}
A cup, a bottle and a vacuum flask, and what crosses the border of each.
:::

## Two numbers fix the rest {#sec:zer-two-numbers}

Now take a closed system that is as simple as possible: 1 mol of helium in a cylinder with a piston. What can you say about it? It has a volume, a pressure, a temperature, a density, an energy. A colour too, or none. The list is long. Must you measure everything?

Try it. Somebody tells you that the volume is 20 L and the temperature 300 K. Then the pressure is no longer free. The gas law gives 1.25 bar, and if you measure it, you will find this. The density is fixed as well, for it is 4.00 g in 20 L. And so is the energy of the atoms. Two numbers, and all the rest follows.

So the states of 1 mol of a gas form a map with two directions (@fig:zer-two-numbers-enough). A point on the map is a [state]{.idx}. You may name a point by $V$ and $p$, or by $V$ and $T$, or by $T$ and $p$, as you may name a place on a hill by two numbers of different kinds. An equation that ties $p$, $V$ and $T$ together is called an [equation of state]{.idx}. For a thin gas it is $pV = nRT$. For water it is a long formula in a computer program. In both cases it exists, and this is an experience and not a theorem.

::: figure fig:zer-two-numbers-enough {fig=p3-01-two-numbers-enough width=0.82}
The map of the states of 1 mol of an ideal gas. Each point is a state. Choose $V$ and $p$, and the line on which you stand gives you $T$.
:::

If the amount of substance can change, you need one number more. If the system is a mixture, you need the composition too. Chapter 9 counts the numbers that are free for each kind of system. For one pure substance in a closed vessel, and all of it a gas or all of it a liquid, the count is two.

Two numbers are enough, but not any two will do. Take 1 g of water at the normal pressure of the air. Somebody tells you the pressure and the volume, 1.0001 cm³. Is the temperature fixed? Look at the densities: water has 999.90 kg/m³ at 1 °C and again at 7 °C [@nistfluid2026]. So there are two states with this pressure and this volume. With the pressure and the temperature you never have this trouble as long as the water stays liquid.

## Cut it in half {#sec:zer-cut-in-half}

Imagine a thin wall in the middle of the cylinder. Each half now has 0.5 mol, 10 L, and half of the energy. But each half still has 300 K and 1.25 bar. So there are two kinds of quantities (@fig:zer-cut-in-half).

- An [extensive]{.idx} quantity doubles when you put two equal systems together: mass, volume, amount of substance, energy, heat capacity.
- An [intensive]{.idx} quantity stays the same: temperature, pressure, density, concentration.

::: figure fig:zer-cut-in-half {fig=p3-01-cut-in-half width=1}
One system cut into two equal parts. Some numbers are halved, and some stay.
:::

Divide one extensive quantity by another, and you get an intensive one. Mass divided by volume is the density. Volume divided by amount is the molar volume, $V_\mathrm{m} = V/n$. The small m always stands for "for one mole". It turns a statement about this cylinder into a statement about the substance, and tables are full of such quantities.

::: figure fig:zer-sort {fig=p3-01-sort-the-quantities width=0.96}
Twelve quantities in two columns. Below stands the test: put two equal systems together and look at the number again.
:::

::: pitfall pit:zer-neither (Not everything is one of the two)
Put two equal cubes of ice together. The surface does not double, because two faces have disappeared inside. And the square root of a volume does not double either. Most quantities of this book are extensive or intensive, but the test comes first and the name comes second.
:::

Temperature is intensive, and energy is extensive. This explains a thing that puzzles many people. A cup with 250 g of water at 90 °C is far too hot for a hand, and a bathtub with 150 kg of water at 40 °C is pleasant. Let both cool to 20 °C. The cup gives 73 kJ and the tub gives 12,500 kJ. "Hot" and "much energy to give" are two different statements.

## When there is no single number {#sec:zer-not-in-balance}

All of this needs one condition that is easy to forget. A rod of copper has one end in boiling water and the other end in ice water. What is its temperature? The question has no answer. The rod has one temperature here and another one there (@fig:zer-not-in-balance).

::: figure fig:zer-not-in-balance {fig=p3-01-not-in-balance width=1}
A rod between a hot bath and a cold one. The rod as a whole has no temperature. A thin slice of it has one.
:::

Heat flows through the rod without end, so it is not in equilibrium, even though each reading stays the same for hours. "Nothing changes" is not enough. You must also ask if anything flows. Cut the rod off from both baths, and wait: only now does it come to one temperature.

We say that a system is in an equilibrium state when it has one temperature and one pressure, nothing flows in it, and nothing changes if we leave it to itself. The map of states has room for such states only. When a gas rushes out of a bottle or a reaction runs in a hot corner, the system leaves the map for a while. It comes back to it at another point. We will use this often: we need not know what happens between two points if we know the points.

::: figure fig:zer-check-which-border {fig=p3-01-check-which-border width=0.81}
For question 1. Two borders for one pan.
:::

Real things can fool us here. A piece of window glass seems to rest, but it is a frozen liquid that is still on its way, and it takes far too long for us to see. Two pieces of glass with one temperature and one pressure can have different densities, depending on how fast they were cooled. They remember their past. A system in equilibrium has no memory.

::: check chk:a-state-in-few-numbers
1. @fig:zer-check-which-border shows a pan of soup on a stove with two borders. Which border makes the sentence "No matter crosses it" true, as long as the lid is tight?
2. Is a balloon that you blow up an open or a closed system while you blow? And after you tie the knot?
3. Which of these are intensive: the boiling point of water, the mass of a coin, the density of gold, the heat capacity of a pot, the molar mass of water?
4. You know $V$ and $n$ of an ideal gas. Do you know its state?
5. A cup of tea stands in a room, and its temperature falls. Is the tea in thermal equilibrium with the room? Is the tea at one moment (nearly) in an equilibrium state?
:::

A system in equilibrium has no memory. That sentence sounds harmless, and it is the strongest one in this chapter. What can you do with it?
