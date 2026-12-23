---
title: Where it breaks
---

Go back to your seat on the pass. You counted those who stepped off the flat piece on the right side, and you wrote them down as "over". It is evening now, and you compare notes with somebody in the right valley. The numbers do not agree. What can have happened?

Three things. Some of your people turned round behind the first bend and came back. Some people arrived below who never passed your seat. And towards evening the left valley sent fewer people up than you thought. Each of these happens to molecules.

## Those who come back {#sec:pas-come-back}

In a liquid a molecule at the pass is not free. The solvent pushes it from all sides. It goes over, gets a push, comes back, gets another push, goes over again. Your count says "three crossings", and only one molecule has arrived.

This is the work of $\kappa$ in @eq:pas-eyring. It is the share of the crossings that count, and it is never above one for walkers who obey Newton. How small can it be? We let 60,000 walkers start at the top of a smooth hill, with friction and random pushes of a warm liquid (@fig:pas-those-that-come-back). With little friction $\kappa$ is 0.95. With a friction that stops the walker about as fast as the hill drives it, $\kappa$ is 0.62. With four times as much it is 0.23.

::: figure fig:pas-those-that-come-back {fig=p4-08-those-that-come-back width=1}
Left, the ways of some computed walkers that start at the top and go to the right. Two of them come back. Right, the share $\kappa$ against the friction, in units of the force of the hill. Dots: 60,000 walkers each. Line: a formula of Kramers. Computed, with an invented hill.
:::

So $\kappa$ makes the true constant *smaller* than the count. As long as it is above a tenth, it moves the height by less than 6 kJ/mol at room temperature. For such walkers the count is an upper limit. If you choose a bad place to sit, not at the pass but beside it, more people cross your line without arriving. The best place is the one where the fewest cross. P14 makes a whole method of this sentence.

## Those who never climb {#sec:pas-tunnel}

A hydrogen atom is not a ball. It is so light that quantum mechanics spreads it over a length. In our count, one state of the motion along the way needs a length of $h/\sqrt{2\pi mk_\mathrm{B}T}$. For a hydrogen atom at 25 °C this is 100 pm. The top of the pass of $\ce{H3}$ is not much longer than this. So there is a chance to find the atom on the other side without ever having had the energy of the top. This is a *tunnel*. For a carbon atom the same length is 29 pm, and tunnels matter much less.

::: figure fig:pas-through-the-hill {fig=p4-08-through-the-hill width=1}
The line of Arrhenius for $\ce{H + H2}$. The count gives a nearly straight line. The quantum line bends and gets flat in the cold, because the tunnel does not need warmth [@lique2014]. Dots: Schulz and Le Roy, measured in 1965, as in @fig:pas-computed-and-measured.
:::

Chapter 5 showed a line that gets flat in the cold (@sec:war-flat). Here you can see how much of it the tunnel makes. In a table of constants it leaves three marks.

- *The line of Arrhenius bends* and gets flat in the cold. From the quantum constants between 200 and 300 K you read $E_\mathrm{a} = \qty{25}{kJ/mol}$. That is 12 *less* than the threshold. Between 1000 and 1500 K it is 39.
- *The entropy looks strange.* A flat line meets the far axis too low. A step with a tunnel shows a small $\Delta H^\ddagger$ and a $\Delta S^\ddagger$ far below zero, although the pass is not tight.
- *Heavy hydrogen is much slower.* A deuterium atom has twice the mass and goes through far less. @exr:pas-heavy-hydrogen lets you compute how much slower it is without any tunnel. What you find above this is a hint.

The tunnel makes the true constant *larger* than the count. For $\ce{H + H2}$ at 300 K it is a factor of about five.

## Those who are not replaced {#sec:pas-not-in-balance}

The third bet was the balance. High states must be filled again as fast as they empty over the top. In a liquid each molecule is pushed all the time, and this is nearly always enough. Two cases remain.

*A thin gas.* If a molecule meets a partner only rarely, nobody lifts it up again. Those with enough energy leave, and the crowd near the top gets thin (@fig:pas-not-in-balance). Then the constant falls with the pressure. This is the subject of Chapter 9.

*A low pass.* If a step is as fast as the warmth can be brought, there is no crowd at all, and the word "height" loses its meaning. In water two partners cannot meet faster than they can swim to each other. A constant of $\qty{7.4e9}{L/(mol.s)}$ would have a "height" of 16.7 kJ/mol in @eq:pas-height. It is the height of no pass. It is the slowness of water (Chapter 12).

::: figure fig:pas-not-in-balance {fig=p4-08-not-in-balance width=1}
The crowd at each height, in the valley and up to the top. Left, in balance. Right, a thin gas: those above the top leave and are not replaced. Drawings.
:::

## And the map itself {#sec:pas-the-map-itself}

All of this assumes that the map is right. For three hydrogen atoms it is right to a few tenths of a kJ/mol. For a larger molecule in a liquid an error of 5 or 10 kJ/mol is easily made. By @ex:pas-heights-and-times this is a factor of about 8, or of more than 50, in the time. So look at the height first when a computed rate is wrong, and at $\kappa$ later.

Some steps have no pass on the map at all. When ethane falls apart, the energy only rises, up to the plain, and there is no top. The count still works, but you must ask for the place where $\Delta G$ is highest, and not the energy. This place moves when it gets warmer (@exr:pas-a-pass-that-moves).

@fig:pas-where-it-breaks collects the assumptions, the direction of each error, and the place where it is repaired.

::: figure fig:pas-where-it-breaks {fig=p4-08-where-it-breaks width=1}
Four bets, what happens when each is lost, and where the repair is told.
:::

::: check chk:where-it-breaks
1. A measured constant is half of a computed one. Which of the three stories of this section can explain it, and which one cannot?
2. A step of a proton has $E_\mathrm{a} = \qty{20}{kJ/mol}$ and $A = \qty{1e6}{1/s}$ near 25 °C. Which two explanations do you have for the small $A$?
3. Why can $\kappa$ from walkers who come back never be above one?
4. Somebody computes a height with an error of ± 6 kJ/mol and then argues whether $\kappa$ is 0.8 or 0.9. What do you say?
:::

The theory has now been praised and scolded. It is your turn to use it, on the oldest table that this volume has.
