---
title: One seat
---

Before we ask how a clever carrier works, we need a simple one. Think of a molecule with a single place where one molecule of oxygen can stay for a while. This place is the *seat*, and the oxygen is the *guest*.

## The pressure of a guest {#sec:hbn-pressure}

How much oxygen is there to be bound? In a gas we count it by its *partial pressure* $p$, the part of the pressure that oxygen makes. Blood is a liquid. For blood, $p$ is the pressure of oxygen in a gas that is in balance with it. So "blood at 5.3 kPa" is blood that would neither take up nor give off oxygen beside a gas in which oxygen has 5.3 kPa.

This chapter uses three pressures. In blood that comes from the lung, $p$ is 10.0 to 13.3 kPa. In blood that comes back from a body at rest, it is 4.0 to 5.3 kPa [@wikipediabloodgas2026]. We take the upper ends, 13.3 and 5.3 kPa. For a muscle that works hard we take half of the second one, 2.7 kPa. The last number is our model and not a measurement. Doctors and many papers count in millimetres of mercury, and 1 kPa is 7.50 mmHg. The three pressures are then 100, 40 and 20 mmHg.

## Half full at one pressure {#sec:hbn-half-full}

A guest does not stay for ever. It comes, it sits, it goes, and another one comes. At a steady pressure as many seats are taken each second as become free. @fig:hbn-one-seat-counts shows what that means for twelve seats.

::: figure fig:hbn-one-seat-counts {fig=b1-06-one-seat-counts width=1}
Twelve molecules with one seat each, at three pressures. On the left 4 of 12 seats are taken, in the middle 6, on the right 8. The pressure is a half, one and two times the half pressure. Which seats are taken changes all the time. How many are taken stays nearly the same.
:::

::: definition def:hbn-saturation (Saturation) {lean="none: a definition, with nothing to prove"}
The *saturation* $Y$ of a carrier is the share of its seats that are taken. It is a number from 0 to 1. The *half pressure* $p_{50}$ is the pressure at which $Y = 0.5$.
:::

Look again at the numbers. The pressure doubles from the middle to the right, and the taken seats go from 6 only to 8. There are two reasons for this. Fewer seats are free, so fewer guests find one. More seats are taken, so more guests leave.

::: derivation der:hbn-one-seat (The curve of one seat)
*What comes in.* A free seat meets guests more often when there are more of them. So the number of seats that fill up each second is proportional to $p$ and to the share of free seats, $1 - Y$. We write it $a\,p\,(1 - Y)$.

*What goes out.* A guest leaves without asking how many others there are. So the number that become free each second is proportional to $Y$. We write it $b\,Y$.

*The balance.* Both are equal: $a\,p\,(1 - Y) = b\,Y$. Now find the half pressure. At $Y = \tfrac12$ the equation gives $a\,p_{50} = b$. Put $b = a\,p_{50}$ into the balance, and $a$ falls out:

$$p\,(1 - Y) = p_{50}\,Y .$$

Solve for $Y$:

$$Y = \frac{p}{p + p_{50}} . $$ {#eq:hbn-one-seat}

*Check.* At $p = p_{50}$ it gives 1/2. At a tiny pressure it is nearly $p/p_{50}$, a straight line. At a high pressure it comes near to 1 and never reaches it. For $p$ equal to a half and to two times $p_{50}$ it gives 1/3 and 2/3, the 4 and the 8 of twelve seats in @fig:hbn-one-seat-counts.
:::

::: lean der:hbn-one-seat
**A computer checked this.** Lean checked that the balance of coming and going holds when, and only when, $Y = p/(p + p_{50})$. It also checked that $Y$ grows with the pressure, never reaches 1, and is one half at $p_{50}$ and at no other pressure. The two rates went in as they are: one is proportional to $p$ and to the free seats, the other to the taken seats. Whether a real carrier behaves like this, only a measurement can say.
:::

You can get the same equation from the law of mass action (@law:far-mass-action). There $K = Y/((1 - Y)\,p)$, and $p_{50} = 1/K$. The half pressure is small when the seat holds well. So $p_{50}$ is a measure of the *hold*, but it runs the other way round: a low half pressure means a firm hold.

::: definition def:hbn-binding-curve (Binding curve) {lean="none: a definition, with nothing to prove"}
A **binding curve** shows the share of taken seats for each pressure or concentration of the guest. For a carrier with one seat it is @eq:hbn-one-seat.
:::

One guest and one seat: this curve comes back for every molecule that is held in one place of a protein. In Chapter 8 it is the curve of an enzyme, with the sugar in the place of the oxygen.

## What is delivered {#sec:hbn-delivered}

A carrier is not good because it is full. It is good when it gives much away. It takes the load $Y_1$ at the pressure of the lung and keeps $Y_2$ at the pressure of the muscle. The difference is what the muscle gets.

::: figure fig:hbn-field {fig=b1-06-field-saturation width=1}
The binding curve of one seat with a half pressure of 3.55 kPa. The load in the lung is 0.79. At rest 0.60 is kept, and in hard work 0.43. The height between two dots is what is delivered.
:::

@fig:hbn-field has a carrier with one seat and with the half pressure of blood, 3.55 kPa. In the lung only 79 of 100 seats are filled, and 43 are still taken in the muscle that works hard. So 36 of 100 seats deliver.

Could another half pressure do better? Make the hold firmer, and the carrier is full in the lung and full in the muscle. Make it looser, and it is half empty in both. @fig:hbn-poor-carrier shows the two bad cases and the best one between them.

::: figure fig:hbn-poor-carrier {fig=b1-06-poor-carrier width=1}
Three carriers with one seat, loaded at 13.3 kPa and unloaded at 2.7 kPa. The firm one keeps nearly all, the loose one never fills. The best one between these two pressures has a half pressure of 6.0 kPa, and it delivers 38 of 100.
:::

So a carrier with one seat has a ceiling. Between these two pressures *no* half pressure gives more than 38 of 100 seats. The curve is too lazy: it needs a wide range of pressures to go from empty to full. To do better one needs a curve that is steeper in the middle, and @eq:hbn-one-seat has nothing that could make it steeper.

Nature uses such a simple carrier where a steep curve is not needed. *Myoglobin* is a small protein in muscle, one chain with one seat [@wikipediamyoglobin2026]. Its half pressure is 0.31 kPa [@seiyama2006]. At 2.7 kPa it is still 90 percent full, so it takes over the oxygen that blood leaves. It lets go only when the pressure in the muscle falls near to zero. It is a poor carrier and a good store.

::: check chk:hbn-read-load
@fig:hbn-read-load has the binding curves of two carriers with one seat, A and B.

1. Read the half pressure of A and of B.
2. How much does each of them deliver between 12 kPa and 3 kPa?
3. Which one holds more firmly?
4. The pressure of the lung falls from 12 to 9 kPa. Which carrier loses more of its load?
:::

::: figure fig:hbn-read-load {fig=b1-06-check-read-load width=1}
For @chk:hbn-read-load. Two carriers with one seat, invented for this page.
:::
