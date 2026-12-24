---
title: Who carries it?
---

Close a loop out of a zinc strip, a copper strip, a wire and a box of vinegar. A current runs, 1 mA perhaps. Walk around the loop with a finger, as in @fig:mob-two-relays, and ask at each place: what moves here?

In the wire the answer is an old friend. Electrons drift from the zinc to the copper. The atoms of the metal stay at home (S14, Chapter 8). At the copper strip the wire ends, and with it the world of free electrons. The liquid has molecules of water, molecules of acid, and a few ions. An electron that wants to go on finds no road.

And yet the current goes on. If it did not, electrons would pile up in the copper, and their charge would stop all others within a moment. Volume P2 computed how short that moment is, for a cell without its bridge (@ex:ele-no-bridge). So something in the liquid must take over. There are two things that can: ions with a plus and ions with a minus.

## The same count at each line {#sec:mob-one-count}

Draw a line through the loop, anywhere, and count what crosses it in one second. Do it once in the wire and once in the liquid. In @fig:mob-count-at-a-line both counts are done.

::: figure fig:mob-count-at-a-line {fig=p7-01-count-at-a-line width=1}
Two lines through one loop, and what crosses each of them in the same short time. In the wire ten electrons go to the copper. In the liquid six plus charges go one way and four minus charges go the other way. An invented count.
:::

In the wire it is easy. A current of 1 mA is $0.001/(1.602\times10^{-19}) = 6.2\times10^{15}$ electrons in each second. All of them have the same charge and go the same way.

In the liquid two streams cross the line. Positive ions go toward the copper, and negative ions go toward the zinc. Do the two streams cancel? This is a trap. Think of a purse. It gets fuller when somebody puts money in, and it also gets fuller when somebody takes a debt out. A plus that goes to the right and a minus that goes to the left change the right side in the same way. So the two streams *add*. Six plus to the right and four minus to the left make ten charges, as many as in the wire.

Why must the count be the same? Suppose more charge came in at one end of a piece of the loop than left it at the other. The piece would fill up with charge. The voltage that this makes grows until the count is equal again. In a loop of this size it takes far less than a thousandth of a second. After that, one number belongs to the whole loop, and we call it the current $I$.

Did you notice what the direction of $I$ is? By an old agreement it is the way of positive charge. So $I$ goes against the electrons in the wire and along with the positive ions in the liquid. In this volume an arrow in a picture has the name of what moves. It never has only the word "current", because then half of all readers would turn it round.

## Where the carrier changes {#sec:mob-at-the-border}

At the surface of each strip one relay ends and the other begins. What happens there cannot be a mere handing over, because an electron cannot become an ion and go on. There must be a chemical reaction, one that takes or gives electrons.

At the zinc, atoms leave the metal:
$$ \ce{Zn -> Zn^2+ + 2e-} $$
Each atom leaves two electrons to the wire and puts two plus charges into the liquid. At the copper the electrons need a taker. In vinegar the first candidate is
$$ \ce{2H+ + 2e- -> H2} $$
Two electrons go out of the metal, and two plus charges vanish from the liquid. @fig:mob-what-happens-at-the-border shows both borders. Look at them as one act. A plus came in at one side of the liquid and a plus went out at the other. No electron was in the water at any time.

::: figure fig:mob-what-happens-at-the-border {fig=p7-01-what-happens-at-the-border width=1}
The two borders of the liquid. Left: a zinc atom goes into the water and leaves two electrons behind. Right: two electrons meet two ions of hydrogen at the copper. The water molecules are left out, and nothing is to scale.
:::

This gives the current a chemical price. You can compute it, because each electron has to be paid for with an atom or an ion.

::: example ex:mob-price-of-an-hour (The zinc of one hour)
The system is the zinc strip. A current of 1.0 mA leaves it for one hour. How much zinc goes into the liquid?

*The charge.* $Q = It = 0.0010 \times 3600 = \qty{3.6}{C}$.

*The electrons.* One mole of them has 96,485 C, so $3.6/96{,}485 = 3.73\times10^{-5}$ mol.

*The zinc.* Two electrons for each atom, so $1.87\times10^{-5}$ mol, and with 65.38 g/mol this is 1.2 mg.

*Is it plausible?* A strip of a few grams would last for months at this current. In a real box of vinegar more zinc goes than this, because acid also eats zinc without any wire. Chapter 12 has the reason.
:::

If there is no reaction that takes electrons, or if it is slow, the current is small, however salty the water is. Half of this volume is about that border. In this chapter we look the other way, into the middle of the liquid, and we choose experiments in which the borders cannot spoil the answer.

## The liquid stays neutral {#sec:mob-stays-neutral}

One worry is left. If plus goes one way and minus the other, does the liquid not split into a plus half and a minus half?

It does not, and the borders are the reason. For each two electrons that leave the zinc, a $\ce{Zn^2+}$ comes into the liquid beside it. Minus ions arrive there from the other side, and plus ions go away. The three numbers fit so that each small volume of the liquid keeps as much plus as minus. If they do not fit for a moment, a heap of charge begins to grow, and its own force sets the ions right. What does change is *which* ions are there. Near the zinc the liquid gets richer in zinc ions, and near the copper poorer in $\ce{H+}$. @sec:mob-share comes back to this with numbers.

So the liquid is a road with two lanes. How good a road is it? For this you need no picture of ions at all. You need a box, a ruler and a resistance.

::: check chk:who-carries-it
1. Look at @fig:mob-check-who-moves. Four people each say one sentence about the same loop. Who is right?
2. In a box, $3\times10^{15}$ ions of $\ce{Na+}$ go to the right through a line in each second, and $5\times10^{15}$ ions of $\ce{Cl-}$ go to the left. How large is the current?
3. A box has only $\ce{Ca^2+}$ and $\ce{Cl-}$ in its water. In one second $1\times10^{15}$ calcium ions cross a line and carry half of the current. How many chloride ions cross it, and in which direction?
:::

::: figure fig:mob-check-who-moves {fig=p7-01-check-who-moves width=0.9}
For question 1. The loop of this section with four sentences about it.
:::
