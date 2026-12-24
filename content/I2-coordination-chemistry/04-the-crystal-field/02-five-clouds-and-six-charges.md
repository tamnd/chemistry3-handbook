---
title: Five Clouds and Six Charges
---

We go back to the simplest case that there is: one metal ion, far away from everything.

## An ion without neighbours {#sec:cfs-alone}

::: figure fig:cfs-free {fig=i2-04-metal-without-neighbours width=1}
The five d orbitals of an ion that has no neighbours. Their shapes and directions are different, and their energy is the same.
:::

Five orbitals and one energy. If you put an electron into this ion, it does not matter which of the five you choose. Why not? Because an empty room has no directions. The names x, y and z are ours. We have drawn three lines through the ion, and the ion knows nothing of them. Turn your head, and "up" is somewhere else, while the energy of the electron has not changed.

That is all we need to know about the free ion. The five orbitals are equal because nothing round the ion tells one direction from another.

Now something comes that has a direction.

## Meet the five {#sec:cfs-meet}

::: figure fig:cfs-five-clouds {fig=i2-04-five-clouds-in-space width=1 interactive=turn-the-clouds}
The five d orbitals, all seen from the same side. The axis x points towards you, y to the right, z up. We draw the clouds in one colour, because here only their place counts. On the screen you can turn each one and put charges round it.
:::

Take your time with this picture, for everything in the chapter comes out of it. The names tell where the lobes are.

- $\mathrm{d}_{xy}$ has four lobes in the plane of x and y, and they lie *between* the axes. The same goes for $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ in their planes.
- $\mathrm{d}_{x^2-y^2}$ has four lobes in the plane of x and y as well, but they lie *on* the axes.
- $\mathrm{d}_{z^2}$ has two large lobes on the axis z, and a ring round the waist.

That looks unfair. Four clover leaves and one odd fellow with a ring. Keep this thought. We shall come back to it, because the ring is the place where most people stop believing.

## Six visitors {#sec:cfs-visitors}

Now the ligands come. We make them as simple as possible.

::: model mod:cfs-point-charges (Ligands as point charges) {lean="none: a rough model of a complex, not a theorem"}
Each ligand is a point with a negative charge. It stands at a fixed distance from the metal and never moves. It has no electrons of its own that could mix with those of the metal. The metal keeps its five d orbitals with their shapes. The only thing that happens is that the electrons of the metal and the points push each other away.
:::

You can see at once that this is not true. A water molecule is no point. It has no charge as a whole, although its oxygen end is a little negative. Wait with your protest until the end of the chapter. We shall need it there.

Six points come along the axes, two on each, until they stand at the corners of an octahedron. Look down from above at the four in the plane.

::: figure fig:cfs-aims {fig=i2-04-aims-at-and-aims-between width=1}
Two clouds of the plane between x and y, with the four charges of this plane, seen from above. Left the lobes aim at the charges. Right they aim between them.
:::

Here is the whole idea in one picture. An electron in the left cloud spends much of its time just where a negative charge sits in front of it. That costs energy. An electron in the right cloud is in the gaps. It is pushed too, but less. The left cloud is *turned* by an eighth of a full turn against the right one, and there is no other difference between them. The shape is the same. Without the charges the energy would be the same.

So the visitors do what the empty room could not do. They give a meaning to "on the axis" and "between the axes".

Go through the others. $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ are like $\mathrm{d}_{xy}$, only in another plane. In each plane stand four charges on the axes, and the lobes lie between them. An octahedron looks the same along x, along y and along z. So these three must have the same energy: nothing could make one of them better than the other two.

That makes three below, and $\mathrm{d}_{x^2-y^2}$ above. And the one with the ring?

## The odd one {#sec:cfs-z-squared}

$\mathrm{d}_{z^2}$ aims at two charges with its two large lobes, and its ring lies in the plane where the other four stand. So it belongs to the ones that aim at charges. That seems reasonable. But does it have *exactly* the same energy as $\mathrm{d}_{x^2-y^2}$, which aims at four charges with four lobes and has no ring? It looks like luck.

It is not. Look at how many clover leaves with lobes on the axes one could draw. One in the plane of x and y. One in the plane of x and z. One in the plane of y and z. That is three, and with the three that aim between the axes it would be six. But there are only five d orbitals. Where is the sixth?

::: figure fig:cfs-z-squared {fig=i2-04-why-z-squared-counts-too width=1}
Two clover leaves with lobes on the axes, one in the plane of x and z and one in the plane of y and z. Added together they give the cloud with the ring. Both have two lobes on z, and these add up; on x and y each has only one pair, and they join to a ring.
:::

The three on the axes are not independent. Their shapes are the functions $x^2-y^2$, $y^2-z^2$ and $z^2-x^2$. Add all three and you get zero. So if you know two, you know the third, and there is room for only two of them. The custom is to take $x^2-y^2$ as it is, and to take the *sum* of the other two as its partner:

$$(z^2 - x^2) + (z^2 - y^2) = 2z^2 - x^2 - y^2.$$

This is the full name of $\mathrm{d}_{z^2}$. The short one leaves out the ring.

And now the energy is no longer luck. A clover leaf with its lobes on x and z sees four charges in front of it, exactly as $\mathrm{d}_{x^2-y^2}$ does. An octahedron does not know which axis we call z, so the two have the same energy. The same holds for the one on y and z. If two functions have the same energy in a field, then each mixture of them has it too. The cloud with the ring is such a mixture. It has the energy of a clover leaf because it *is* two clover leaves.

::: pitfall
"The orbital with the ring points along z, so the ligands on z are special." In an octahedron no ligand is special. If you had called the vertical axis x, the ring would lie round x, and the energies would be the same five numbers.
:::

## Two shelves {#sec:cfs-sorted}

::: figure fig:cfs-sorted {fig=i2-04-sorted-two-and-three width=1}
The answer to the prediction. The five clouds with six charges on the axes, on two shelves. Two aim at the charges and stand above. Three aim between them and stand below.
:::

Two above and three below. We call the two groups shelves, because electrons will be put on them. They have names that come from the study of symmetry, and you will meet them on every page of this volume. The upper shelf is called $\mathrm{e_g}$ and the lower one $\mathrm{t_{2g}}$. For now read them as plain names. The letter e always stands for *two* orbitals with the same energy, and the letter t for *three*. Why there is no other way to divide five orbitals in an octahedron, and what the small signs 2 and g mean, F7 Chapter 11 tells.

Did you choose "two more, three less"? If you chose "one more, four less", you were probably thinking of $\mathrm{d}_{x^2-y^2}$ and did not trust the ring. That was a good doubt, and now you have the reason why it goes away.

::: remark rem:cfs-in-front-and-between (Three words that must not be mixed up)
An orbital "aims at" a ligand if a lobe points to it. It "aims between" ligands if the ligands stand beside its lobes. "Above" and "below" in a drawing of levels mean more energy and less energy. They have nothing to do with above and below in the room. The upper shelf is not nearer to the ceiling.
:::

::: figure fig:cfs-check-sort {fig=i2-04-check-sort-two width=1}
For @chk:cfs-sort. Four charges in a plane, but here somebody has laid the axes x and y in another way.
:::

::: check chk:cfs-sort
In @fig:cfs-check-sort the four charges stand between the axes x and y. The metal and the charges are the same as in @fig:cfs-aims; only our lines are laid in another way.

1. Which of the two clouds aims at the charges now?
2. Which one has the higher energy?
3. Has the energy of the *ion* changed when we laid the axes in another way?
4. What does it mean, then, when a book says "$\mathrm{d}_{x^2-y^2}$ lies above"? What does it leave out?
:::
