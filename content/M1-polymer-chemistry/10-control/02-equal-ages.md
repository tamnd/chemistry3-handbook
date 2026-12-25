---
title: Equal Ages
---

Two places for a race. In the first one a shot is fired, and a thousand people run. After an hour they are not all at the same milestone, but they are close together. In the second one the gate is open all day. People come when they like, run until they are tired, and go home. In the evening you ask everybody how far he ran. Some say two miles, and some say twenty.

::: figure fig:ctl-runners {fig=m1-10-runners-start-together width=1}
One shot and an open gate. Above, all begin together, and nobody stops. Below, each one begins when he likes and stops by chance. The mean way is the same in both. Drawn by lot.
:::

The second place is the flask of Chapter 7. The first one is the living flask. The chance is in both, because nobody decides who gets the next unit. But in the first one *all have the same age*.

## The curve of Poisson {#sec:ctl-poisson}

::: derivation der:ctl-poisson (How wide is a crowd of equal age?) {lean="none: the law of rare events of Volume F1, used for the units of a chain"}
Cut the time into short pieces. In each piece each chain takes up a unit with a small chance. The chance is the same for all chains, because all ends are alike. It may change with time, since the monomer gets less, but then it changes for all of them.

So the units of one chain are a count of rare events in many small pieces. That is the law of @der:cha-rare. If the mean is $X_\mathrm{n}$, the share of the chains with $k$ units is
$$ N_k = \frac{X_\mathrm{n}^{\,k}}{k!}\,\mathrm{e}^{-X_\mathrm{n}} , $$ {#eq:ctl-poisson}
and the square of the spread is equal to the mean (@eq:cha-root). The mean of the squares is the square of the mean plus the square of the spread, $X_\mathrm{n}^2 + X_\mathrm{n}$. The dispersity is the mean of the squares divided by the square of the mean:
$$ \text{Đ} = \frac{X_\mathrm{n}^2 + X_\mathrm{n}}{X_\mathrm{n}^2} = 1 + \frac{1}{X_\mathrm{n}} . $$ {#eq:ctl-width}
:::

For 100 units this gives Đ = 1.01. That is the answer to the question of the first pages. If you chose 2 or 1.5, you thought of a crowd in which some come late or leave early. This is what makes a crowd wide, and not the chance in each step.

::: figure fig:ctl-poisson-flory {fig=m1-10-poisson-and-flory width=1}
Two samples with the same mean of 100 units. The narrow hill is the crowd of equal age, the wide slope is the crowd of Chapter 5, which ends by chance. The shaded band goes from 80 to 120 units. Computed.
:::

::: example ex:ctl-poisson-against-flory (How many are near the mean?)
Both samples have a mean of 100 units. Which share of the chains has 80 to 120 units?

*Equal age.* The spread is $\sqrt{100} = 10$ units. So the band goes two spreads to each side. Adding @eq:ctl-poisson from 80 to 120 gives 96 percent.

*Ends by chance.* Here the share of the chains with *more* than $k$ units is $0.99^{k}$. So the band holds $0.99^{79} - 0.99^{120} = 0.452 - 0.299 = 0.153$, or 15 percent.

*Look back.* In the wide sample the most common chain has one unit, and still the mean is 100. The mean says nothing about how alike the chains are.
:::

In Volume F1 the same curve counted flashes of radium in intervals of 7.5 seconds (@xp:cha-rutherford-geiger). It is the curve of everything that comes one by one, with an equal chance, over an equal time.

## Longer is narrower {#sec:ctl-narrower}

::: figure fig:ctl-width {fig=m1-10-width-falls-with-length width=1}
The dispersity of a crowd of equal age against its mean length, @eq:ctl-width. The grey line at 2 is the crowd that ends by chance. Computed.
:::

The spread grows with the *root* of the length, and the length itself grows faster. So the longer the chains are, the more alike they are in comparison with their length. At 20 units Đ is 1.05, at 500 units it is 1.002. No gel column can see the difference between 1.002 and 1.01, because the column itself makes each peak a little wider.

::: figure fig:ctl-living-or-dying {fig=m1-10-living-or-dying interactive=living-or-dying width=1}
**Step through ten steps of two flasks.** On the left forty chains begin together, and in each step forty units are given out by lot. On the right four chains are born in each step. They grow to their full length at once and die. At the end both sides have used up the same number of units. Watch the mean and the Đ of each side.
:::

Move @fig:ctl-living-or-dying to step 1 and stop there. The left side has forty tiny chains, and the right side has four finished ones. This picture is the whole difference. On the left the reaction makes chains *longer*, and on the right it makes *more* chains.

What do you see at the last step? The left side has a mean of ten units, and its Đ is near 1.1, as @eq:ctl-width wants it. On the right side the chains end by chance, and Đ is near 1.9.

::: check chk:ctl-dispersity (Three samples)
::: figure fig:ctl-check-dispersity {fig=m1-10-check-dispersity width=1}
The numbers of chains against the length for three samples with the same mean of 50 units. Computed.
:::

1. The three samples have a Đ of 1.02, 1.5 and 2.0. Which is which?
2. One of them was made by chains that end in pairs. Which one?
3. A maker promises a sample with a mean of 50 units and Đ = 1.00. What do you think?
:::
