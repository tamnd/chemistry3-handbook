---
title: Three vessels
---

Make tea in a pot. Stand by a lake that a stream runs through. Then think of a fine blood vessel in your fingertip. In which of these three does every molecule of water stay for the same time?

## Fill, run through, or queue {#sec:tnk-three-vessels}

There are three simple ways to give a liquid some time. You can shut it in and wait. You can let it run through a pot in which a stirrer mixes everything. Or you can send it through a pipe, where it moves in a row like people in a queue. All the vessels of this volume are one of these three, or something between them, or a chain of them.

::: figure fig:tnk-three-vessels {fig=t6-01-three-vessels width=1}
The three ideal vessels, cut open. The colour shows how much of A is still there. In the batch it fades with the clock. In the tube it fades along the way. In the stirred tank it does neither.
:::

::: definition def:tnk-batch (Batch reactor) {lean="none: a definition"}
A **batch reactor** is filled, runs for a time $t$ and is emptied. During this time nothing goes in or out, and the mixture is the same at every place of the vessel.
:::

::: definition def:tnk-stirred-tank (Stirred tank reactor) {lean="none: a definition"}
In a **stirred tank reactor** a stream goes in and a stream goes out all the time. The mixture is the same at every place, and so the outlet has the mixture of the tank.
:::

::: definition def:tnk-plug-flow (Plug flow reactor) {lean="none: a definition"}
In a **plug flow reactor** a stream goes through a tube. Each thin slice of it moves as one piece. It does not mix with the slice in front of it or behind it, and across the tube it is the same everywhere.
:::

We say *batch*, *tank* and *tube* for short. In other books you will find the tank as CSTR, for *continuous stirred tank reactor*, and the tube as PFR [@davis2003]. Each of the three definitions asks for something that no real vessel can do. "The same at every place" would need a stirrer that takes no time to mix. "Moves as one piece" would need water that does not stick to the wall. We take the words as they stand, and Chapter 7 asks how wrong they are.

## Who stays for how long? {#sec:tnk-who-stays}

Follow single molecules, and forget the reaction for a moment. In the batch all of them stay for the same time, because somebody opens the drain for all of them at once. In the tube all of them stay for the same time as well: whoever comes in first goes out first.

In the tank it is a lottery. A molecule falls in, the stirrer takes it round, and it may pass the outlet in the first second. Another one circles for an hour. They have a mean time, and hardly any of them stays for just this time.

::: figure fig:tnk-way-of-five-molecules {fig=t6-01-way-of-five-molecules width=1}
Five molecules in each vessel. The length of a bar is the time that one of them stays. In all three vessels the mean of the five bars is the same.
:::

Now you can guess why the pot of the opening lost. A molecule that leaves after one second had hardly a chance to react. One that stays for an hour had more time than it could use. *Time that one molecule wastes does not help another one.* The next section computes the same result from a balance, without a single molecule in it. When two such different ways lead to one number, you may trust it.

## Look around you {#sec:tnk-look-around}

::: figure fig:tnk-like-what {fig=t6-01-like-what width=1}
A pot of tea is nearly a batch. A lake with wind on it is nearly a stirred tank. In a fine blood vessel the red cells go one behind the other, and this is nearly a tube.
:::

The word *nearly* does some work in @fig:tnk-like-what. The tea is stronger near the leaves if nobody stirs. A deep lake has warm water above and cold water below, and in summer they hardly mix. In a wide blood vessel the middle runs faster than the edge. An ideal vessel is a question that you put to the real one: what would you do if you were perfect?

Whether a thing is a batch, a tank or a tube depends also on what you count. A bakery that sends buns on a belt through a long oven is a tube for buns. For the hot air in the oven, which a fan keeps moving, it is much more like a tank.

::: figure fig:tnk-check-which-vessel {fig=t6-01-check-which-vessel width=1}
For the first question below. Six things of daily life, and three ideal vessels.
:::

::: check chk:three-vessels
1. Put each card of @fig:tnk-check-which-vessel to one of the three vessels. Say for each card what you count: water, buns or people.
2. A molecule in a stirred tank has stayed for one hour already. Another one came in just now. Which of them has the better chance to leave in the next minute?
3. A tube is ideal, and somebody shakes it so that neighbouring slices mix. Do all molecules still stay for the same time?
:::
