---
title: System and heat
---

Hold the cold pack for a few minutes. Your hand gets cold, and the pack slowly comes back to the temperature of the room. Two things happened here, one after the other, and it pays to keep them apart.

**First the salt dissolves.** This takes seconds. The thermometer falls from 20.0 °C to 12.3 °C. In such a short time almost no heat gets through the plastic. The pack would get as cold inside a perfect thermos bottle.

**Then the pack warms up again.** This takes many minutes. Now energy comes in from your hand and from the air, until the pack is as warm as the room.

So the pack did not get cold because heat went away. No heat left it. What did the energy do then? Look at the particles in @fig:hea-three-views-cooling. In the crystal each ion sits between ions of the other charge, and they pull each other. To take the crystal apart costs energy. The water molecules turn toward the ions and pull too, and this pays for a large part of the cost, but not for all of it. The rest comes from the motion of the particles. They move more slowly, and slower particles are what a thermometer shows as cold.

::: figure fig:hea-three-views-cooling {fig=p2-03-three-views-cooling width=1}
Ammonium nitrate dissolves, in three views. (b) has the same particles above and below: four ions with +, four with −, and nine water molecules. The arrows stand for speed, and their change is drawn much too large. From 20.0 °C to 12.3 °C the mean speed falls by only 1.3 percent. (c) gives the energy that you must put in to get the solution at the temperature of the start, for each mole of the salt [@wagman1968]. Not to scale.
:::

In the thermos the total energy of the pack stays the same. A part of it changes its form, from motion to the places of the particles. In the hot pack the change goes the other way. There the water pulls the ions so strongly that energy is left over, and the particles move faster. @sec:hea-atoms-as-station counts such costs and gains, bond by bond.

## Draw the border first {#sec:hea-border}

How much energy came in from the hand and the room? Before you answer, say into what. The part of the world that you study is the [system]{.idx}. All the rest is the [surroundings]{.idx}, and between them runs a border. You choose it. It can be a wall of glass, or a line that you only think of.

Now the word heat gets a sharp meaning. [Heat]{.idx} is energy that crosses the border because the two sides have different temperatures. Its symbol is $q$, and it has a sign:

- $q > 0$ when heat goes into the system;
- $q < 0$ when heat goes out of the system.

You look from inside, like the owner of a purse. What comes in counts as plus.

::: example ex:hea-warm-up (Back to the temperature of the room)
A cold pack holds \qty{100}{g} of solution at 12.3 °C. How much heat takes it back to 20.0 °C?

The solution is mostly water, so we take the value of water: one gram needs \qty{4.18}{J} for each kelvin. The rise is $\Delta T = \qty{7.7}{K}$. The heat goes into the pack, so it is positive:
$$ q = \qty{100}{g} \times \qty{4.18}{J/(g K)} \times \Delta T = \qty{3.2e3}{J}. $$
The pack was made with $n = \qty{10.0}{g} / \qty{80.04}{g/mol} = \qty{0.125}{mol}$ of ammonium nitrate. For each mole this is
$$ \frac{q}{n} = \qty{26}{kJ/mol}. $$
The table gives 25.7 for a solution with a great excess of water. That is no surprise, since the 12.3 °C came from this table. In a real pack the solution is not dilute, and a tenth of it is not water. So expect a real one to differ.
:::

The \qty{3.2}{kJ} are not a property of the pack. They belong to a border. @fig:hea-system-borders shows the same few minutes three times.

::: figure fig:hea-system-borders {fig=p2-03-system-borders width=1}
One event, three systems. The dashed line is the border, and the system is shaded. (a) Heat goes into the pack. (b) The same heat goes out of the hand and the room. (c) The heat moves inside the system, and nothing crosses the border.
:::

For the pack $q$ is $+\qty{3.2}{kJ}$. For the hand and the room it is \qty{-3.2}{kJ}, because they lose what the pack gets. If the system is everything together, then $q$ is zero. All three are right. A sign with no system named is neither right nor wrong. It says nothing.

In chemistry the system is most often the reacting substances and the liquid that they are in. From now on this is our choice, unless we say otherwise.

## Two words for two signs {#sec:hea-two-words}

A process is [endothermic]{.idx} when the system takes in heat on the way, once it is back at the temperature of the start. It is [exothermic]{.idx} when the system gives heat out. @fig:hea-heat-into-out has examples of both.

::: figure fig:hea-heat-into-out {fig=p2-03-heat-into-out width=0.8}
The two signs of $q$, seen from the system. Heat that comes in raises the energy of the system. Heat that goes out lowers it.
:::

The condition about the temperature matters. In the thermos the cold pack takes in no heat at all, and still we call the process endothermic. We ask what it takes to come back to 20 °C, and the answer is $+\qty{3.2}{kJ}$. For the hot pack the answer is \qty{-7.3}{kJ}.

One more trap is in the words of every day. We say that the pack "gives cold" to the ankle. Nothing called cold moves. The ankle is warmer than the pack, so energy goes from the ankle into the pack. The ankle gets cooler because it loses energy.

## Hot is not the same as much heat {#sec:hea-heat-and-temperature}

Sparks fly from a grinding wheel. Each one is a small grain of iron that glows, and many of them hit your sleeve and do nothing. A bath at 40 °C can warm your whole body. How can a grain at 1000 °C do so little?

::: estimate est:hea-spark (A spark and a bath)
Take a grain of iron with a diameter of $d = \qty{0.10}{mm}$. One cubic centimetre of iron has a mass of about 8 g, so the grain has the mass
$$ m = \qty{8}{g/cm^3} \times \frac{\pi}{6}\,d^3 = \qty{4e-6}{g}. $$
Iron needs about \qty{0.45}{J} for each gram and kelvin. To cool from 1000 °C to 20 °C the grain gives out
$$ m \times \qty{0.45}{J/(g K)} \times \qty{980}{K} = \qty{2e-3}{J}. $$
A bath holds \qty{100}{kg} of water. To cool from 40 °C to 20 °C it gives out
$$ \qty{100}{kg} \times \qty{4.18}{J/(g K)} \times \qty{20}{K} = \qty{8e6}{J}. $$
:::

The bath can give four thousand million times as much energy as the spark. @fig:hea-heat-is-not-temperature draws both energies as squares. We left out that hot iron needs more energy for each kelvin than cold iron, and that a spark burns while it flies. Both make the energy of the spark larger, at most by some twenty times and not by a million. Do not test it with your eyes: a spark can still burn an eye, so people wear glasses at the wheel.

::: figure fig:hea-heat-is-not-temperature {fig=p2-03-heat-is-not-temperature width=0.8}
Temperature as a thread, energy above 20 °C as an area. At the scale of the blue square, the square of the spark has a side of half a micrometre. Calculated for the grain and the bath of @est:hea-spark.
:::

Temperature tells you which way heat will go when two things touch. It does not tell you how much. For that you need the amount of matter as well, and what the matter is.

Can heat go in while the temperature stays level? Think of \qty{100}{g} of ice from the freezer in a pot, on a hotplate that gives it a constant \qty{500}{W}, which is \qty{500}{J} in each second. @fig:hea-heating-curve shows what the thermometer does.

::: figure fig:hea-heating-curve {fig=p2-03-heating-curve width=0.8}
From ice to steam, with 500 W into 100 g. Calculated for a pot that loses no heat and keeps its steam at normal pressure. The values come from three tables: liquid and steam [@wagman1968], the melting [@feistel2006, table 19] and ice [@iapws2009, table 6]. The heat capacity of each form is taken as constant.
:::

Twice the line goes level. For 1.1 minutes heat flows in and the ice stays at 0 °C while it melts. Then the water warms up, and at 100 °C the line is level again, for 7.6 minutes. The energy goes into the bonds between the molecules. Some of them have to break before ice can flow, and nearly all of them before water becomes steam. On the average the molecules do not get faster.

So we have seen a temperature that falls with no heat going out, and heat that goes in with no rise of the temperature. The two are tied together only when nothing else happens in the system: nothing melts, dissolves or reacts. Then, and only then, a rise $\Delta T$ needs the heat
$$ q = C_p\,\Delta T. $$ {#eq:hea-heat-capacity}
Here $C_p$ is the [heat capacity]{.idx} of the system, the heat for each kelvin. The small $p$ says that the pressure is held constant. For \qty{100}{g} of water it is \qty{418}{J/K}.

::: check chk:system-and-heat
1. Sweat dries on your skin. The system is the sweat. What is the sign of $q$? What is it if the system is your body?
2. A closed thermos bottle holds hot tea and a piece of ice. The system is all that is in the bottle. What is $q$ until the ice has melted, and what does a thermometer in the tea show?
3. "The hot pack has much heat in it, so it is exothermic." What is wrong with the first half of the sentence?
4. In @fig:hea-heating-curve the line of the water is less steep than the lines of ice and of steam. What does this say about their heat capacities?
5. A pack with twice the salt and twice the water has the same two rooms. Does it get colder than 12.3 °C? Does it cool the ankle for longer?
:::

Heat is one way for energy to cross the border. There is a second one, and it needs no difference of temperature. A pack that swells pushes the air away, and to push is to work. When a reaction makes a gas, must we count this too?
