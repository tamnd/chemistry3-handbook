---
title: Rings and squares
---

A chain has two ends. What happens when you join them? Benzene does this, and so do the red dye of blood and the green dye of leaves. The walls are gone. Is there still a reason for levels?

## The ring must close {#sec:box-ring}

Walk along a ring of the length $L$, with $x$ as the way that you have gone. The floor is flat, so $\psi$ is a wave. After one round you are at the place where you began, and the function must have the height that it had there. It must also have the same slope. A wave that comes back with another height would have two values at one place (@fig:box-ring-must-close).

::: figure fig:box-ring-must-close {fig=q1-02-ring-must-close width=0.95}
A wave around a ring, drawn as a height over the ring. Left, three whole waves, and it closes. Right, three and a third, and it does not. The right one is no function on a ring.
:::

So a whole number of *whole* waves must fit, $L = \lambda, 2\lambda, 3\lambda, \ldots$ In the box half a wave was enough. Put $\lambda = L/j$ into @eq:box-motion.

::: law law:box-ring (Levels of a ring) {evidence=kuhn1949 lean="none: a whole number of waves put into the energy of motion"}
An electron on a flat ring of the length $L$ has the levels
$$ E_j = \frac{j^2h^2}{2m_\mathrm{e}L^2}, \qquad j = 0, \pm 1, \pm 2, \ldots $$ {#eq:box-ring}
:::

Three things are different from the box.

*The lowest level is zero.* On a ring $j = 0$ is allowed. The function is flat: the same height everywhere, no bend, no energy of motion. In the box this was forbidden, because the walls asked for zero at the ends. Here nobody asks. The electron does not sit still at one place, either. It is everywhere on the ring with equal chance.

*The numbers go up faster.* For the same length the unit is four times as large as in the box.

*All other levels come in pairs.* The numbers $+2$ and $-2$ give the same energy, and they are two different states. You can see the pair as a sine and a cosine on the ring. One has its hills where the other has its nodes (@fig:box-ring-levels-in-pairs). Or you can see it as one wave that runs to the left and one that runs to the right, and Chapter 3 says how a wave runs.

::: figure fig:box-ring-levels-in-pairs {fig=q1-02-ring-levels-in-pairs width=0.95}
Levels of a chain and of a ring of the same length, 0.834 nm. On the ring there is one level at zero, and then they come two and two. Six electrons fill the ring up to $j = \pm1$.
:::

::: figure fig:box-close-the-ring {fig=q1-02-close-the-ring width=0.8 interactive=close-the-ring}
A wave on a ring. On the web page you change its length until the end meets the beginning.
:::

::: example ex:box-ring-of-six (Six electrons on a ring)
Benzene has six carbon atoms in a ring, with bonds of 139 pm, and each atom gives one electron to the ring. The way around is $6 \times 0.139 = 0.834$ nm. The unit of energy is
$$ \frac{4 \times \qty{0.376}{eV.nm^2}}{(\qty{0.834}{nm})^2} = \qty{2.16}{eV}. $$
Two electrons go to $j = 0$, and four to $j = \pm 1$. The smallest jump goes from 1 to 2:
$$ (2^2 - 1^2) \times \qty{2.16}{eV} = \qty{6.48}{eV}. $$
This is light of 191 nm, far in the ultraviolet. So the model says that benzene has no colour, and that is right. Six electrons on a *chain* of the same length took violet light at 328 nm. Closing the ring nearly doubles the jump.
:::

If you count the way along a circle through the six atoms, and not along the bonds, it is a little longer, and the jump becomes 5.9 eV. So do not read more than the size from such a number. Kuhn used the same idea for the dye of blood. He saw it as a closed ring for electrons [@kuhn1949].

## Two states, one energy {#sec:box-degenerate}

When different states have the same energy, we speak of **degeneracy**. The level is *twofold degenerate* if there are two of them. The word sounds like an illness. It means only that several states share one level.

Where does it come from? Look at a square, a flat box with the side $L$ in both directions. The electron has a wave along $x$ and one along $y$, each with its own number, and the energies add:
$$ E = \frac{h^2}{8m_\mathrm{e}L^2}\left(j_1^2 + j_2^2\right), \qquad \psi = \frac{2}{L}\sin\frac{j_1\pi x}{L}\sin\frac{j_2\pi y}{L}. $$ {#eq:box-square}

The lowest state is $(1,1)$ with 2 units. Then come $(1,2)$ and $(2,1)$, both with 5 units. In @fig:box-square-drum you see why they *must* be equal. Turn the square by a quarter, and one function becomes the other. But a square that you turned by a quarter is the same square. How could the energy know the difference?

::: figure fig:box-square-drum {fig=q1-02-square-drum width=0.95}
The functions $(1,2)$ and $(2,1)$ in a square box, seen from above. Full and dashed lines mark the two signs. A quarter turn carries one into the other.
:::

This is the rule behind nearly all pairs of equal levels in chemistry: *if a turn or a mirror leaves the box as it was and changes one state into another one, the two have the same energy.* For the ring any turn will do. For a cube there are three directions, so $(1,1,2)$, $(1,2,1)$ and $(2,1,1)$ are three states with one energy. The three p orbitals of an atom (@sec:orb-three-numbers in P1) are of this kind, too.

Now break the symmetry. Pull the square a little, so that it is longer along $x$. Then the state with two half waves along $x$ gets cheaper than the one with two along $y$, and the level splits. Whenever an experiment shows one line that becomes two, ask what has lost its symmetry.

::: remark
**A pair without a turn.** In the square $(1,7)$ and $(5,5)$ have the same energy, since $1 + 49 = 25 + 25$. No turn carries one into the other. Such a pair is an accident of the numbers. In a real molecule an accident does not last, because no real box is exactly flat. A pair that comes from symmetry stays, as long as the symmetry does.
:::

Count again how many electrons fill the ring without leaving a level half full: 2, then 6, then 10. The next chapters of this volume need these numbers, and Chapter 12 makes chemistry out of them.

::: check chk:box-ring
1. A ring and a box have the same length and hold six electrons each. In which one is the smallest jump larger, and by which factor?
2. Why may the function on a ring be flat, and in a box not?
3. Order the levels of a square up to 10 units, and write down how many states each one has.
4. A square is pulled along $x$ and gets 10 % longer there. What happens to the level $(1,1)$, and what happens to $(2,2)$?
:::
