---
title: Problems
---

You need $F = \qty{96485}{C/mol}$ and $RT/F = \qty{25.7}{mV}$ at 25 °C. One mmol/L is one mol/m³. "Our partner" is the one of @sec:way-current-falls: one electron, 1 mmol/L, $D = \qty{7e-10}{m^2/s}$. All solutions here are solutions on paper.

## Short ones {#sec:way-short-ones}

::: exercise exr:way-four-seconds {level=1 kind=computation}
A plate in still liquid has 144 µA one second after a step. What does it have after 4 s, after 9 s and after 0.25 s? You need no $D$ and no concentration for this.
:::

::: exercise exr:way-layer-of-an-hour {level=1 kind=computation}
How thick would the diffusion layer of our partner be after one hour? Which current density would belong to it? Say why you will hardly find this in a real glass.
:::

::: exercise exr:way-limit-from-a-layer {level=1 kind=computation}
Copper ions take two electrons each. A solution has 20 mmol/L of them, much extra salt, and $D = \qty{7.1e-10}{m^2/s}$ (round value). The still layer is 0.20 mm. How large is the limiting current density in mA/cm²? How large is it when a pump makes the layer 0.020 mm thin?
:::

::: exercise exr:way-two-speeds {level=1 kind=computation}
A disc has a limiting current of 0.42 mA at 600 turns in a minute. (a) What do you expect at 2400 turns? (b) At which speed would it be 0.63 mA? (c) By which factor does the still layer change from 600 to 2400 turns?
:::

## Two ideas in each {#sec:way-two-ideas}

::: exercise exr:way-d-from-a-line {level=2 kind=data}
Invented readings with a small scatter. A plate of 0.50 cm² in still liquid with much extra salt; the partner gives one electron and has 2.0 mmol/L.

| time, s | 1.0 | 2.0 | 4.0 | 9.0 | 16 |
| --- | --- | --- | --- | --- | --- |
| current, µA | 152 | 108 | 75 | 51 | 38 |

Compute $I\sqrt t$ for each reading. Is Cottrell's law a good description? Find $D$. A friend has taken a plate that is 5 percent larger than he thinks. By how much is his $D$ wrong, and in which direction?
:::

::: exercise exr:way-feels-its-edge {level=2 kind=estimation}
A disc of 25 µm radius sits in an insulating wall. After a step the current first follows Cottrell's law, and later it is $4zFDc^*r$. (a) At which time are the two equal, for our partner? (b) How long would it take for a disc of 1 mm radius? (c) You want to test the root of the time over a factor of ten, starting at 0.1 s. Which of the two discs do you take?
:::

::: exercise exr:way-warm-oxygen {level=2 kind=computation}
Water in contact with air holds 12.77 mg/L of oxygen at 5 °C, 8.26 mg/L at 25 °C and 6.95 mg/L at 35 °C [@usgs2011]. Oxygen has $D = \qty{2.1e-9}{m^2/s}$ at 25 °C. Take 1.15 and 2.69 × 10⁻⁹ m²/s at 5 and 35 °C; we computed these from the viscosity of water. (a) Compute the limiting current density of oxygen through 0.50 mm of still water at the three temperatures. (b) Warm water holds much less oxygen. Why does iron not rust more slowly in it, if the walk of oxygen decides? (c) What could happen in an open pot that is heated to 90 °C?
:::

::: exercise exr:way-which-part-is-slow {level=2 kind=computation}
**Which part is slow?** Our partner reacts on a disc with $j_\mathrm{k} = \qty{0.50}{mA/cm^2}$. Its limiting current is 0.311 mA/cm² at 400 turns and 0.622 mA/cm² at 1600 turns in a minute. (a) Compute the current density at both speeds. By which factor does it grow? (b) You raise the voltage by 0.1 V, and $j_\mathrm{k}$ becomes 7.0 times as large. Compute both again. (c) In which of the four cases is the way the longer wait? (d) What would you change, voltage or speed, to get the most from the weakest of the four?
:::

::: exercise exr:way-profile-and-current {level=2 kind=data views=true}
Use @fig:way-profiles-of-a-minute. (a) Draw the tangent at the metal for the curves of 1 s and of 16 s, and read where they reach the full concentration. (b) Turn both into current densities. (c) Without a new formula, sketch the current against the time from 1 to 64 s through your two points and two more. (d) A curve in the same picture has a tangent that reaches the full concentration at 235 µm. When was it?
:::

::: exercise exr:way-where-are-the-volts {level=2 kind=computation}
**Where are the volts?** Silver is deposited from 10 mmol/L of silver nitrate in 0.10 mol/L of potassium nitrate at 25 °C. The still layer is 50 µm, and $D$ of silver ions is $\qty{1.69e-9}{m^2/s}$. The crossing is so fast that you may forget it. The liquid has 1.45 S/m. (a) How large is the limiting current density? (b) A current density of 3.0 mA/cm² flows. How many millivolts does the lack of silver cost at the metal? (c) The reference electrode sits 1.0 cm away. How many millivolts does the liquid take? (d) You double the extra salt. Which of the two numbers changes, and how?
:::

## Longer ones {#sec:way-longer-ones}

::: exercise exr:way-no-extra-salt {level=3 kind=derivation}
A thin solution has only silver nitrate. Silver ions go to the metal and are deposited there. The nitrate does not react. In the steady state it stands still in the mean, so its walk and its pull cancel. (a) Write this down with @eq:way-three-ways and find the field from the slope of the concentration. Use $u = DF/RT$ (@der:mob-einstein). (b) At each place there is as much silver as nitrate. Put the field into the stream of the silver. (c) How large is the limiting current compared with the one in much extra salt? (d) Where has the factor come from, in words?
:::

::: exercise exr:way-step-back {level=3 kind=derivation}
A step takes the concentration at the metal from $c^*$ to zero. At the time $t_\mathrm{r}$ a second step brings it back to $c^*$: what was made at the metal now reacts back. The second law is linear, so solutions may be added. (a) Write the second step as a new hollow that starts at $t_\mathrm{r}$, with the opposite sign. Show that for $t > t_\mathrm{r}$
$$ j = zFc^*\sqrt{\frac D\pi}\Bigl(\frac{1}{\sqrt t} - \frac{1}{\sqrt{t - t_\mathrm{r}}}\Bigr). $$
(b) Compute $j$ at $2t_\mathrm{r}$, divided by the current just before the second step. (c) Some of what was made has walked away. Which part of the charge of the first step has come back at $2t_\mathrm{r}$? (d) A measured ratio in (b) is −0.10. What may have happened to the product?
:::

::: exercise exr:way-foil-with-two-sides {level=3 kind=derivation}
A foil has the thickness $L$. At $x = 0$ it gives its hydrogen away, so the concentration is zero there. Through the back at $x = L$ nothing can go. (a) Think the foil away and put a mirror picture behind it, so that you have a sheet from 0 to $2L$ with zero at both faces. Why does nothing cross the middle? (b) A single hollow from one face has the slope $c^*/\sqrt{\pi Dt}$ at its own face. The hollow from the face at $2L$ also reaches $x = 0$, and it must be repaired there by a further hollow from $-2L$, and so on. Show that the first correction gives
$$ j \approx zFc^*\sqrt{\frac{D}{\pi t}}\,\bigl(1 - 2\,\mathrm{e}^{-L^2/Dt}\bigr). $$
(c) When is one percent missing? (d) Find this time for $L = 55$ µm and 25 µm with $D = \qty{2.3e-11}{m^2/s}$. Compare with @fig:way-slope-at-each-time.
:::

::: exercise exr:way-error-of-the-grid {level=3 kind=derivation}
In a step, the part $\lambda$ of each box jumps to the left, the same part to the right, and the rest stays. (a) Write the rule for the new amount. Which $\lambda$ is the rule of the mean, and what is $\lambda$ in terms of $D$, $\tau$ and $h$? (b) Try a zigzag: the boxes are $1, -1, 1, -1$ and so on. What does one step make of it? (c) For which $\lambda$ does the zigzag grow? (d) Explain the numbers 0, 1, −1, 3, −6 of the paper lab, and the swing of its ratios at $\lambda = \tfrac12$. (e) You make the boxes three times narrower to see more. How many times more steps do you need at least for the same time?
:::

::: exercise exr:way-ball-in-time {level=3 kind=derivation}
Now the whole law for a ball with the radius $r_0$. (a) Count on shells, as in @der:way-sphere, and show that
$$ \frac{\partial c}{\partial t} = \frac{D}{r^2}\,\frac{\partial}{\partial r}\Bigl(r^2\,\frac{\partial c}{\partial r}\Bigr). $$
(b) Put $w = r\,(c^* - c)$ and show that $w$ obeys the second law of a flat plate. (c) Which value has $w$ at the ball, and which one far away? Take the solution from @der:way-profile. (d) Find the slope of $c$ at the ball and derive @eq:way-sphere. (e) A ball with a radius of 5 µm eats oxygen: after which time is the steady part nine times the other one, with $D = \qty{2.1e-9}{m^2/s}$?
:::
