---
title: Two roads to mercury
---

In @ex:mon-mercury you saw the road down. Now walk both roads yourself, with the numbers of 1951. Then turn the screws. Which wrong number would close the gap?

::: lab lab:mon-mercury-two-roads (One liquid, two roads) {kind=data data=P6/mercury-1951}

All the work is with numbers. No mercury is needed, and none should be on your table. The numbers are from one paper [@douglas1951]. It uses the calorie, and one calorie has 4.184 J. The gas constant is 1.98719 cal/(mol K) in this unit.

*The vapour pressure* near the boiling point, from the equation that Beattie, Blaisdell and Kaminsky fitted to their measurements:

| Pressure in mmHg | 740 | 750 | 760 | 770 | 780 |
| ------------------ | ------: | ------: | ------: | ------: | ------: |
| Temperature in °C | 355.102 | 355.845 | 356.580 | 357.307 | 358.026 |

*The heat capacity of the liquid* under its own vapour. It comes from the heat of hot capsules that fell into an ice calorimeter. The value at −38.88 °C is extrapolated:

| Temperature in °C | −38.88 | 0 | 100 | 200 | 300 | 356.58 |
| ----------------------- | -----: | -----: | -----: | -----: | -----: | -----: |
| Heat capacity in cal/(mol K) | 6.7578 | 6.6967 | 6.5752 | 6.5050 | 6.4840 | 6.4922 |

*From the cold*: the solid has 14.34 cal/(mol K) at −38.88 °C, from heat capacities down to 3 K. The melting adds 2.38 cal/(mol K).

1. *The gas.* Compute the entropy of the vapour at 356.58 °C and 760 mmHg (101,325 Pa), with an atom of 200.59 u.
2. *The jump.* Find the slope of the vapour pressure at 760 mmHg from the points at 750 and 770. With the slope compute $\Delta H/T$ for an ideal vapour.
3. *The cooling.* Take the mean of each two neighbours of the second table, multiply by $\ln(T_2/T_1)$, and add up. You get the entropy that the liquid loses on its way down.
4. *The road down.* What is left for the liquid at −38.88 °C?
5. *The road up.* Add the two numbers from the cold. How large is the gap?
6. *Turn the screws.* What happens to the road down when the slope of the vapour pressure is 1 % larger? When all heat capacities of the liquid are 1 % larger? When the mass of the atom is 1 % larger? How far would you have to turn each screw to close the gap?

:::

Finish your own work before you read on.

| Step | J/(K mol) |
| :-------------------------------------------- | -----------: |
| gas at 356.58 °C, from the mass | 190.40 |
| jump, from the slope of 13.68 mmHg/K | −94.25 |
| cooling of the liquid | −27.25 |
| liquid at −38.88 °C, road down | 68.90 |
| solid, and the melting | 60.00 + 9.96 |
| liquid at −38.88 °C, road up | 69.96 |

Table: Both roads with the simple calculation of this lab.

**The gap.** It is 1.1 J/(K mol) here. In the text it was 0.9, because the authors corrected the jump. The liquid takes up some room, and the vapour is not fully ideal. This makes the jump smaller by 0.15 J/(K mol).

**The screws.** One percent of the slope moves the road down by 0.94, and one percent of the heat capacities by 0.27. One percent of the mass moves it by 0.12. To close the gap the slope would have to be 1.1 % too large, or the heats of the liquid 4 % too large, or the mass 9 % too small. The authors trust the pressure at the boiling point to 0.03 %, and their own heat capacities of the liquid to 0.3 % in most of the range. The mass is known to better than that. So these three screws are tight.

**What is left?** The road up. The entropy of the solid is 60 J/(K mol), and one percent of it is 0.6. So an error of 1.5 to 2 % in the old heats would be enough. The authors write that they suspect these too. But a suspicion is no measurement. An honest table says 69.0 and 70.0, and says that nobody has explained the gap *here*.

## Find Planck's constant {#sec:mon-find-h}

One more turn. Suppose that nobody knew $h$. Then the road up and the vapour together would give it. Go up from the solid to the vapour with heats only: $69.96 + 27.24 + 94.10 = 191.30$ J/(K mol). Put this into the formula of the gas and look for the $h$ that fits. @exr:mon-find-h asks you to do it. *A constant from the glow of hot bodies comes out of a heater and a pressure gauge.* This is what Otto Sackur and Hugo Tetrode did with mercury in 1912. The notes tell the story.
