---
title: A real exchanger
---

A house needs fresh air, and in winter the used air takes the heat of the house along when it leaves. A box with thin sheets lets the two streams of air pass each other in counter-flow. A research group measured such a box and gave the numbers to everybody [@siegele2019]. Is the box as good as our formula says?

::: lab lab:hxr-real-steps (How many units has this box?) {kind=data data=T2/heat-exchangers}

**The table.** Cold air comes from outside and leaves as fresh air for the room. Used air comes from the room and leaves for the outside. Each row is a mean over 30 minutes. The flow of the fresh air in g/s is computed by us from the measured volume, pressure and temperature. The file of the project has all 15 rows.

| Flow set in m³/h | Fresh air in g/s | Outside in °C | Fresh in °C | Room in °C | Used in °C |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 25.3 | 11.98 | 20.18 | 20.95 | 13.06 |
| 80 | 25.8 | 4.01 | 19.41 | 20.94 | 6.10 |
| 80 | 26.4 | −3.90 | 18.52 | 20.94 | −0.86 |
| 110 | 35.3 | 11.98 | 20.02 | 20.97 | 13.22 |
| 110 | 35.6 | 4.01 | 19.10 | 20.97 | 6.35 |
| 110 | 36.1 | −3.86 | 17.86 | 20.92 | −0.63 |
| 150 | 47.0 | 11.97 | 19.83 | 20.95 | 13.44 |
| 150 | 47.9 | 4.00 | 18.73 | 20.97 | 6.81 |
| 150 | 49.4 | −3.95 | 17.26 | 20.92 | 0.03 |

1. Draw one row as two lines along the wall. Which temperatures stand at the warm end, and which at the cold end?
2. Compute the two steps for each row, and their logarithmic mean.
3. Compute the share $E$: the rise of the fresh air, divided by the whole way from outside to room.
4. The number of units is the rise of the fresh air divided by the mean step. Why? Compute it for each row.
5. Compute the heat in W, with 1.006 J/(g K) for air. Then compute $UA$.
6. Compare rows with the same flow. What does a cold day do to the share and to the heat?
7. Compare rows with the same weather. The flow goes from 80 to 150 m³/h. What happens to $E$, to the units and to $UA$?
8. Compare your $E$ with $N/(1+N)$.

:::

## What the numbers say {#sec:hxr-lab-steps}

Cover this part until you have your own table.

| Flow | Outside | Mean step in K | Share $E$ | Units | Heat in W | $UA$ in W/K |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 12 °C | 0.92 | 0.914 | 8.9 | 209 | 228 |
| 80 | 4 °C | 1.80 | 0.910 | 8.6 | 400 | 223 |
| 80 | −4 °C | 2.72 | 0.903 | 8.2 | 596 | 219 |
| 110 | 12 °C | 1.09 | 0.894 | 7.4 | 286 | 262 |
| 110 | 4 °C | 2.10 | 0.890 | 7.2 | 540 | 258 |
| 110 | −4 °C | 3.14 | 0.877 | 6.9 | 789 | 251 |
| 150 | 12 °C | 1.29 | 0.875 | 6.1 | 372 | 289 |
| 150 | 4 °C | 2.51 | 0.868 | 5.9 | 710 | 282 |
| 150 | −4 °C | 3.82 | 0.853 | 5.6 | 1054 | 276 |

*A cold day gives more heat but not a better exchanger.* From 12 to −4 °C the heat grows nearly three times. The share stays nearly where it was, and it even falls by one or two percent. The step between the streams grows with the weather, and the heat grows with the step. The box is the same box.

*More flow makes the wall better and the result worse.* From 80 to 150 m³/h the air runs faster, its film gets thinner, and $UA$ grows by a quarter. But there is nearly twice as much air to be warmed. So the units fall from 8.9 to 6.1, and the share falls with them.

*The formula is good to two percent.* For nine units it says 0.90, and the measured share is 0.91. All measured shares are a little too high. There is a reason. The stream of used air was some percent larger than the stream of fresh air, though the group had asked for equal streams. A smaller stream goes further (@thm:hxr-effectiveness).

Now the doubts. The group gives 5 % for the error of the flow. The steps at the ends are one degree on mild days, and the thermometers are good to 0.05 to 0.10 K. So the units of the first row could be 8 or 10. A good sentence for your report is: "This box has six to nine transfer units, and the flow decides how many."
