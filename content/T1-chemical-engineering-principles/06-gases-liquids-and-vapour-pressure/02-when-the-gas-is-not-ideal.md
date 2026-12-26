---
title: When the gas is not ideal
---

A steel bottle of 50 L stands on a balance. It is filled with methane, up to a pressure of 100 bar, at 25 °C. The law of the last section says that 3.24 kg of gas went in. The balance would say 3.80 kg. There is more than half a kilogram too much, and no error in the sum.

::: example ex:vap-cylinder (More gas than the law allows)
*The question.* How much methane is in 50 L at 25 °C and 100 bar? The pressure is the whole one. You do this sum on paper. Filling such a bottle is the work of a trained person at a station that is built for it.

*With the simple law:*
$$ n = \frac{pV}{RT} = \frac{\qty{1.00e7}{Pa} \times \qty{0.0500}{m^3}}{\qty{8.314}{} \times \qty{298.15}{}} = \qty{202}{mol}, \qquad 202 \times \qty{16.04}{g/mol} = \qty{3.24}{kg} . $$

*With measured numbers:* tables say that at this pressure and temperature methane fills only 0.852 of the volume that the simple law gives [@nistgasesz2026]. The same bottle therefore holds more:
$$ n = \frac{202}{\qty{0.852}{}} = \qty{237}{mol}, \qquad 237 \times \qty{16.04}{g/mol} = \qty{3.80}{kg} . $$

*Look back.* The law is wrong by 17 percent here. For a flat tyre you would not notice. For somebody who sells gas by the meter and buys it by the balance, it is the whole profit.
:::

## The number that repairs the law {#sec:vap-meet-z}

The number 0.852 has a name and a letter. It is the *compression factor* $Z$, and it says how much of the ideal volume the real gas needs. $Z = 1$ is a gas that obeys. $Z = 0.85$ is a gas that is 15 percent smaller than it should be, and $Z = 1.10$ is one that is 10 percent larger.

Where do you get it? From measurements. Somebody has weighed the gas at many pressures, and tables keep the results. @fig:vap-compression-factor has three gases at 25 °C.

::: figure fig:vap-compression-factor {fig=t1-06-compression-factor width=1}
The factor $Z$ of three gases at 25 °C, from the tables of NIST, which rest on measurements [@nistgasesz2026]. The grey line is the ideal gas. At 1 bar all three begin on it.
:::

| Whole pressure, bar | Methane | Nitrogen | Hydrogen |
| ---: | ---: | ---: | ---: |
| 1 | 0.998 | 1.000 | 1.001 |
| 10 | 0.983 | 0.998 | 1.006 |
| 50 | 0.918 | 0.996 | 1.030 |
| 100 | 0.852 | 1.004 | 1.060 |
| 200 | 0.824 | 1.056 | 1.123 |
| 300 | 0.913 | 1.142 | 1.188 |

Look at 100 bar. If you had only nitrogen, you would call the simple law excellent. With methane it fails badly. So the question "is 100 bar much?" has no answer until you say *of what*.

::: figure fig:vap-cylinder-slider {fig=t1-06-cylinder-slider width=1 interactive=vap-cylinder-slider}
Two bottles of the same size, at the same temperature and the same pressure. In the left one is the gas of the simple law, in the right one is methane. Slide the pressure up and watch how the right bottle runs away from the left one, and how it comes back later.
:::

## Two reasons that pull against each other {#sec:vap-two-pulls}

The simple law forgets two things. Molecules attract each other when they come near, and molecules need room themselves. The two work in opposite directions (@fig:vap-z-explained-by-two-pulls).

*Attraction* makes the gas smaller. At a middle pressure neighbours are near enough to feel each other. They pull each other together a little, the gas takes less room, and $Z$ goes below 1.

*Room* makes the gas larger. At a high pressure the molecules are close to each other, and what cannot be pressed is the molecules themselves. Now $Z$ climbs, and at last it goes above 1.

::: figure fig:vap-z-explained-by-two-pulls {fig=t1-06-z-explained-by-two-pulls width=1}
Three pressures. In the thin gas the molecules hardly meet. In the middle their attraction wins, and on the right their size does. The arrows show attraction. The drawing is not to scale.
:::

Hydrogen at 25 °C shows only the second effect, because its small molecules attract each other so weakly. Methane shows the first and then the second. Chapter 13 of Volume P1 turns the two reasons into an equation (@eq:gas-van-der-waals). An engineer who needs one number takes a table.

## When may you forget $Z$? {#sec:vap-one-percent}

Nobody wants to look up $Z$ for the air in a balloon. A good question is: from which pressure on is the simple law wrong by more than one percent? @fig:vap-one-percent-map has the answer for four gases. We took it from the same tables.

::: figure fig:vap-one-percent-map {fig=t1-06-one-percent-map width=1}
The pressure at which the simple law begins to be wrong by one percent, at different temperatures. Below its line a gas is good to one percent. Mind the scale on the left: each step up is ten times the pressure.
:::

Three rules come out of the picture.

1. **At the pressure of a room nearly every gas is good.** Even carbon dioxide has 0.995 at 20 °C and 1 bar.
2. **A gas that is close to becoming liquid is bad.** Carbon dioxide passes one percent already at 2 bar, propane at 5 bar has 0.915. Both can be made liquid at 25 °C with pressure. Nitrogen cannot, and it is good up to more than 100 bar.
3. **Heat helps.** Hot molecules rush past each other, and the attraction counts for less. Methane is good up to 6 bar at 25 °C and up to 15 bar at 100 °C.

And the water vapour in the air of a room? It has only 1 to 4 kPa. That is so thin that you can forget $Z$ until the end of this chapter.

::: remark
**Nitrogen looks better than it is.** Its line in @fig:vap-one-percent-map climbs high near 25 °C, because there the two effects are nearly equal and cancel. The molecules do attract, and they do need room. You do not see it, because the two errors have opposite signs. A result that is right for this reason can go wrong a little further on: at 50 °C the line is lower again.
:::

::: figure fig:vap-check-ideal-or-not {fig=t1-06-check-ideal-or-not width=1}
For question 1 below. Six gases in six pipes, with their temperature and their whole pressure.
:::

::: check chk:vap-not-ideal
1. For which gases in @fig:vap-check-ideal-or-not would you use the simple law without looking anything up? For which would you be most careful?
2. At 200 bar and 25 °C methane has $Z = 0.824$. Does the bottle hold more or less than the simple law says? By how many percent?
3. Hydrogen at 200 bar has $Z = 1.123$. A driver fills up a car with hydrogen and computes with the simple law. Is the tank fuller or emptier than he thinks?
4. Why can $Z$ of methane go down first and up later?
:::
