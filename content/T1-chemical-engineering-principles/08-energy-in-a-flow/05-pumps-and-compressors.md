---
title: Pumps and compressors
---

Back to the two pumps at the beginning. Both raise a pressure. One gets hot, the other one does not. You have all that you need now, except for one sentence about work.

## The work of a shaft {#sec:enf-shaft}

::: definition def:enf-shaft-work (Shaft work) {lean="none: it names a kind of energy that crosses a line"}
Work that crosses the line through something that turns or pushes, or through a cable, is called **shaft work**. The work that pushes a stream over the line does not belong to it, because the enthalpy has it already. The sign is $\dot W_\mathrm{s}$, and it is positive when the work goes into the box.
:::

Put the line round a pump that gives no heat away. @eq:enf-flow says $\dot W_\mathrm{s} = \dot m\,(h_2 - h_1)$. So the work is known as soon as $h_2$ is known. But where do you get $h_2$ from?

Think of the smallest step. A machine raises the pressure of a kilogram by a tiny bit $\Delta p$. The kilogram has the volume $v$. What does the step cost? Look back at the piece in @fig:enf-pushing-in-pushing-out. To push it in costs $pv$. To push it out on the other side costs $(p + \Delta p)\,v$, because the pressure is higher there. The machine has to pay the difference:
$$ \Delta w = v\,\Delta p . $$ {#eq:enf-small-step}

That is the key to this section: *a rise in pressure costs as much as the volume that you have to push through it*. This is for the best machine that is possible, one without friction. A real machine needs more.

::: figure fig:enf-squeeze-gas-or-water {fig=t1-08-squeeze-gas-or-water width=1}
A wall comes nearer. In the gas the molecules fly against it and bounce off faster than they came. In the liquid they already stand close, and the wall hardly moves at all.
:::

One kilogram of water has a volume of 0.0010 m³. One kilogram of air at 20 °C and 1 bar has 0.841 m³. That is 841 times as much. You can see the answer to the riddle coming.

## Seven bar more, twice {#sec:enf-two-pumps}

::: example ex:enf-two-pumps (Water and air from 1 to 8 bar)
*The question.* How much work does one kilogram need, and how warm does it get? No heat goes through the wall, and there is no friction. The start is at 20 °C.

*Water.* The volume stays as it is. So all small steps cost the same, and we can take them together:
$$ w = \qty{0.0010}{m^3/kg} \times \qty{700}{kPa} = \qty{0.70}{kJ/kg} . $$
Nearly all of it goes into the pressure and hardly any into heat. The water stays at 20 °C.

*Air, first try.* If you take the 700 kPa in *one* step, you get $0.841 \times 700 = 589$ kJ/kg. But this is too much, because the air gets smaller on the way, and the later steps cost less. It also gets hotter, and that makes it larger again. So take small steps. After each one compute the new enthalpy, from it the new temperature, and from that the new volume:

| Number of steps | Work, kJ/kg | End temperature, °C |
| ---: | ---: | ---: |
| 1 | 588.9 | 606 |
| 7 | 290.8 | 309 |
| 70 | 243.8 | 263 |
| 700 | 239.4 | 258.3 |
| 7000 | 239.0 | 257.9 |

*Answer.* The air needs 239 kJ/kg and leaves with 258 °C. That is 340 times as much work as for the water.
:::

You see in the table how the numbers come to rest. A person with a computer can stop here. A person with a formula gets there at once. If the steps are endlessly small, they add up to
$$ \frac{T_2}{T_1} = \left( \frac{p_2}{p_1} \right)^{R/(M c_p)} . $$ {#eq:enf-power-law}

::: derivation der:enf-power-law (From small steps to a power)
In one small step the enthalpy grows by $\mathrm{d}h = v\,\mathrm{d}p$. For a gas whose molecules do not attract each other two things hold: $\mathrm{d}h = c_p\,\mathrm{d}T$, and $v = RT/(Mp)$. So
$$ c_p\,\mathrm{d}T = \frac{RT}{M}\,\frac{\mathrm{d}p}{p} , \qquad \frac{\mathrm{d}T}{T} = \frac{R}{M c_p}\,\frac{\mathrm{d}p}{p} . $$
On both sides stands a small change divided by the thing itself. The sum of such pieces is a logarithm (Volume F1). So $\ln(T_2/T_1) = \frac{R}{M c_p}\,\ln(p_2/p_1)$, and that is @eq:enf-power-law. The temperatures have to be in kelvins.
:::

::: lean der:enf-power-law
**A computer checked this.** Lean checked both directions. If the small step holds at each pressure above zero, the temperature follows @eq:enf-power-law, and a gas on this curve obeys the small step. The small step went in as it is. It needs four things: no heat leaves, there is no friction, the molecules do not attract each other, and $c_p$ does not change with the temperature.
:::

For air the exponent is $8.314/(28.97 \times 1.0045) = 0.286$, with $c_p$ in J/(g K). Test it: $293.15 \times 8^{0.286} = 531$ K, and that is 258 °C. The table says the same, so two different ways have led to one number.

::: figure fig:enf-end-temperature-of-air {fig=t1-08-end-temperature-of-air width=1}
Air of 20 °C is pressed together without heat leaving it, in the model without friction. Already at twice the pressure it has 84 °C.
:::

Now you can answer the question of the beginning. *Where does the work go?* In the water pump there is hardly any work for one kilogram, so there is hardly anything to find. In the air pump the work is in the air: the wall that comes nearer has made the molecules faster (@fig:enf-squeeze-gas-or-water). The hot air warms the pump from the inside, and the pump warms your hand. A part of the warmth at a bicycle pump also comes from friction, because the piston rubs in its tube. Our model does not have this part.

What about a slow hand? If you pump slowly, the heat has time to leave through the wall, and the air stays cooler. This is why the model with "no heat" gives the highest temperature for a pump without friction. A real pump has friction, and friction makes the air hotter. The heat that leaves makes it cooler. Which one wins depends on the pump.

## Press, cool, press again {#sec:enf-in-steps}

A works needs air of 8 bar for its tools. But it does not need *hot* air, and in the pipes the air cools down again anyway. Then all the 239 kJ/kg have gone. Is there a cheaper way?

Look at @eq:enf-small-step once more. The cost is the volume. Hot air has a larger volume than cold air. So cool it *on the way*: press it up to 2 bar, cool it back to 20 °C, press it up to 4 bar, cool it again, and so on.

::: figure fig:enf-compress-in-steps {fig=t1-08-compress-in-steps width=1}
Pressure against volume for one kilogram of air. The area beside the curve is the work. Three steps with cooling between them cut away a part of it.
:::

| Way from 1 to 8 bar | Work, kJ/kg | Hottest air, °C |
| ---------------------------- | ---: | ---: |
| in one go | 239 | 258 |
| two steps with cooling | 204 | 121 |
| three steps with cooling | 193 | 84 |
| at 20 °C all the way, the limit | 175 | 20 |

Three steps save a fifth of the work (@fig:enf-compress-in-steps). They save something else that counts for more in many plants: the machine never gets hotter than 84 °C. Oil, seals and some gases do not stand 258 °C.

And here is a strange thing. After the last cooling the air has 20 °C again, as at the beginning. For such a gas $h$ depends only on the temperature. So the air that leaves has the *same* enthalpy as the air that came in. Where are the 193 kJ? Put the line round the whole, coolers included: they have gone out through the coolers, all of them. A compressor is a heater that also makes pressure. Works that are clever warm their rooms with it.

What did you pay for, then? Not for energy, for the book says that the air has no more of it than before. You paid for air that can *do* something: it can push a piston when it expands. The energy book has no column for this. Volume P3 opens that one.

::: figure fig:enf-check-two-pumps {fig=t1-08-check-two-pumps width=1}
Check question. Two boxes stand in a plant. One raises 1 kg/s of water from 1 to 80 bar, the other one 1 kg/s of air from 1 to 1.1 bar. Which one has the thicker cable?
:::

::: check chk:enf-pumps
1. Answer the question of @fig:enf-check-two-pumps. For the air you may take one step. Why may you do that here?
2. A pump raises water by 7 bar, and all 0.70 kJ/kg turn into warmth by friction in the end. How much warmer does the water get?
3. Why do people turn steam into water *before* they bring it back into a boiler under pressure, and do not press the steam together?
4. Air is pressed from 1 to 8 bar in the evening, when it is cold, and at noon, when it is hot. When does one kilogram need more work? What does @eq:enf-small-step say?
:::
