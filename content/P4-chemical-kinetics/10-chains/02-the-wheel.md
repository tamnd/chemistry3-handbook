---
title: The wheel
---

Think of one bromine atom in the hot gas. It is a radical: one of its electrons has no partner. It meets a hydrogen molecule and pulls one of the two atoms out:
$$ \ce{Br + H2 -> HBr + H}. $$
Now there is one molecule of product. But an odd number of electrons cannot be sorted into pairs, so somebody must be left over, and here it is a hydrogen atom. What will it do? It meets a bromine molecule:
$$ \ce{H + Br2 -> HBr + Br}. $$
A second molecule of product. And what is left over? *A bromine atom.* We are where we began, and @fig:whl-turn has the whole turn.

::: figure fig:whl-turn {fig=p4-10-turn-of-the-wheel width=1}
One turn of the wheel. One molecule of hydrogen and one of bromine go in. Two molecules of hydrogen bromide come out. The bromine atom at the top is there before the turn and after it.
:::

That is the whole idea. Jens Anton Christiansen in Copenhagen printed it in September 1919 [@christiansen1919]. Karl Herzfeld and Michael Polanyi found it too, at nearly the same time [@hinshelwood1929, page 84]. O1 has the same wheel for light and methane (@fig:rad-wheel). There you asked what comes out. Here you ask *how fast*, and for this you must count all steps, also the ones that do not make a turn.

## Start, turn, end and brake {#sec:whl-names}

@fig:whl-steps has the full list. There are five steps in four groups.

::: figure fig:whl-steps {fig=p4-10-start-turn-end width=1}
The five steps. M stands for any molecule that flies by: it gives the energy to open a bromine molecule, and it takes energy away when two atoms join. Count the atoms with a single electron on both sides of each arrow.
:::

- *The start.* A bromine molecule gets a hard knock and falls into two atoms. Its constant is $k_1$.
- *The turn*, in two steps, with $k_2$ and $k_3$.
- *The brake.* A hydrogen atom meets a molecule of the *product* and takes the bromine out of it again: $\ce{H + HBr -> H2 + Br}$. This is step 2 backward, so we call its constant $k_{-2}$.
- *The end.* Two bromine atoms meet and stay together, while a third partner takes the energy away. This is the start backward, with $k_{-1}$.

A particle that carries the chain from one step to the next is called a *carrier*. Here there are two kinds, bromine atoms and hydrogen atoms. The rule for the names is easy, and you need no memory for it. **Count the carriers.** In a start their number goes up. In a turn it stays the same. In an end it goes down.

And in the brake? One carrier goes in, a hydrogen atom, and one comes out, a bromine atom. *The number stays the same.* The brake does not stop the chain. It turns the wheel back by half a turn, as in @fig:whl-back. One hydrogen bromide is lost again, and one hydrogen molecule comes back. The work of the step before was for nothing.

::: figure fig:whl-back {fig=p4-10-way-back-of-the-wheel width=1}
The hydrogen atom has a choice. If it meets bromine, the wheel goes on. If it meets hydrogen bromide, the wheel goes back to where it was. This choice is the brake of 1907.
:::

Here is the answer to the first page. The product does take part, but not in the equation. It stands on the way of the hydrogen atom and catches it.

## Many turns {#sec:whl-many}

People who see the five steps for the first time read them as a list: first step 1, then 2, then 3, and at the end the reaction is over. But a list runs once. Then each start would give two molecules of hydrogen bromide, and that would be all. Turn the wheel in @fig:whl-run and count.

::: figure fig:whl-run {fig=p4-10-run-the-chain width=1 interactive=run-the-chain}
A box after 0, 1 and 4 turns. The molecules of hydrogen and bromine go down by one in each turn, and the hydrogen bromide goes up by two. The one bromine atom is still there. In the reader you turn the wheel yourself.
:::

After four turns there are eight molecules of product from one atom, and the atom is ready for the next turn. How often it goes round is a question of numbers, and @sec:turns-for-each-start answers it for 1907: about two hundred turns for each start.

## The account of one turn {#sec:whl-account}

Is each step possible? A step that climbs costs time. Take the energy that is needed to make each particle from the elements. The tables have 111.87 kJ/mol for a bromine atom, 218.00 for a hydrogen atom, 30.91 for bromine gas and −36.29 for hydrogen bromide [@cox1989]. @fig:whl-account has the heights.

::: figure fig:whl-account {fig=p4-10-account-of-one-turn width=0.8}
The heights of one turn in kJ/mol. The first step climbs by 70. The second falls by 173. The tops of the two small hills are drawn by hand; only the levels are from the table.
:::

The first step, $\ce{Br + H2 -> HBr + H}$, changes the energy by $-36.29 + 218.00 - 111.87 - 0 = +69.8$ kJ/mol. It climbs. Few of the meetings have so much energy, so a bromine atom must wait. The second step, $\ce{H + Br2 -> HBr + Br}$, changes it by $-36.29 + 111.87 - 218.00 - 30.91 = -173.3$ kJ/mol. It falls down a cliff. A hydrogen atom has no reason to wait.

Together a turn gives $69.8 - 173.3 = -103.5$ kJ/mol, and this is what the equation of the reaction has without any atoms. The wheel cannot win more than that, because the atom that goes in also comes out.

The account explains something else. The reaction makes hydrogen atoms slowly and uses them at once. So there are always far fewer hydrogen atoms than bromine atoms. @fig:whl-which-end shows how few.

::: figure fig:whl-which-end {fig=p4-10-why-not-the-other-end width=0.8}
What is in the gas at 301 °C at the start of the first series. One step on the axis is a factor of a million. Computed in @sec:the-steady-state-solves-it from the law of 1907 and the heats of the tables.
:::

For each hydrogen atom there are more than four million bromine atoms. Now ask who can end the chain. Two atoms must meet. If all pairs were equally good, a pair of bromine with hydrogen would be four million times less frequent than a pair of two bromine atoms. A pair of two hydrogen atoms would hardly ever happen. So the end in our list is the only one that counts.

What about the other two backward steps? The turn $\ce{HBr + Br -> H + Br2}$ would have to climb the cliff of 173 kJ/mol, and we leave it out. That is the art of a mechanism. You do not write down all steps that you can think of. You write down those that matter, and you say why you left out the others.

::: check chk:the-wheel
1. Name each of the four steps in @fig:whl-check-name: start, turn, end or brake.
2. Add the two steps of the turn. Which particles are on both sides and drop out? What is left?
3. A friend says: "The brake kills the chain." What is wrong with this sentence?
4. Why does more bromine loosen the brake?
:::

::: figure fig:whl-check-name {fig=p4-10-check-name-the-step width=1}
For check question 1. Four steps of an invented chain in which atoms X and radicals R are the carriers. The product is RX.
:::
