---
title: A window that keeps heat
---

A window has two jobs, and they pull against each other. By day it must let the light in. In winter it must keep the warmth in. For the first job glass is nearly perfect. For the second a pane of glass is poor. This section uses all that the chapter has: faces, free electrons, and films thinner than a wave.

## What a warm pane sends out {#sec:lum-warm-pane}

Everything that is warm shines (@def:sky-thermal-radiation). The sun does it at 0.50 µm, in the middle of visible light. A pane at 10 °C does it at 10 µm, where no eye sees anything (@eq:sky-top-in-micrometres). A black face at 10 °C sends out 364 W for each square metre. That is as much as a small electric heater. It is no loss as long as the other side sends the same amount back. But when the other side is colder, less comes back.

::: figure fig:lum-warm {fig=m3-09-warm-pane-sends-light width=1}
Radiation of the sun and of a pane at 10 °C against the wavelength, both drawn with the same height. The two hardly meet. Glass is clear on the left and black on the right.
:::

At 10 µm window glass is not clear. The net of silicon and oxygen swings there, and it takes the light within a few thousandths of a millimetre [@polyanskiy2024]. For heat radiation a window pane is a black wall. This is good news and bad news. The heat radiation of the room does not fly out through the glass. But the glass takes it, gets warm, and sends out its own.

::: definition def:lum-emissivity (Emissivity) {concept=emissivity lean="none: a definition by a ratio, with nothing to prove"}
The **emissivity** $\epsilon$ of a face is the heat radiation that it sends out, divided by what a black face of the same temperature sends out. It lies between 0 and 1. A face that takes the share $\epsilon$ of the radiation that falls on it also sends the share $\epsilon$. For a solid that lets nothing pass, $\epsilon = 1 - R$.
:::

Why must taking and sending be equal? Put two faces of one temperature opposite each other. If one took more than it sent, it would get warmer by itself and the other colder. That never happens.

Bare window glass has $\epsilon \approx 0.83$. We computed this from its measured index in the infrared [@polyanskiy2024], for all directions together. A smooth face of silver has about 0.01. For silver, light of 10 µm is far beyond the edge of the mirror, and nearly all of it is thrown back.

## Two ways through the gap {#sec:lum-gap}

Two panes with still air between them are better than one. In T2 you computed such a window with resistances in a row (@ex:cdc-window). There one number stood for the whole gap. Now we open it. The heat has two ways across, and it uses both at once.

*Through the air.* A layer of still air of the thickness $d$ lets $\lambda_\mathrm{th}/d$ pass, for each square metre and each kelvin. (T2 writes $\lambda$ for this conductivity. Here $\lambda$ is the wavelength.) With $\lambda_\mathrm{th} = 0.025$ W/(m K) and 16 mm this is 1.56 W/(m² K).

*As radiation.* The warm pane shines at the cold one, and the cold one shines back with a little less. For two faces with the emissivities $\epsilon_1$ and $\epsilon_2$ and a small difference of temperature the exchange is

$$h_\mathrm{r} = \frac{4\,\sigma_\mathrm{SB}\,\bar T^3}{\dfrac{1}{\epsilon_1} + \dfrac{1}{\epsilon_2} - 1}$$ {#eq:lum-gap-of-a-window}

Here $\sigma_\mathrm{SB} = 5.670 \times 10^{-8}$ W/(m² K⁴), and $\bar T$ is the mean temperature of the two faces in kelvin. (In this section every $T$ with an index is a temperature again.) The top line comes from $T_1^4 - T_2^4$, which is close to $4\bar T^3(T_1 - T_2)$. The bottom line counts the radiation that goes to and fro between the faces, just like the light in the stack of @eq:lum-stack. You derive it in @exr:lum-two-warm-faces.

Look at the bottom line. If *one* of the two emissivities is small, its $1/\epsilon$ is large and rules the sum. One face with a coat is enough.

::: figure fig:lum-gap {fig=m3-09-gap-between-panes width=1}
Two panes with 16 mm of still air, bare on the left, with a film of silver on the right. The width of each arrow stands for the heat that takes this way at the same difference of temperature.
:::

::: example ex:lum-window (One window, twice)
*Two panes, 16 mm of still air, mean temperature 283 K. The two outer faces together resist with 0.17 m² K/W. How much heat goes through 1.5 m² when it is 20 K colder outside, with bare glass and with a film of $\epsilon = 0.03$ on one face in the gap?*

*Radiation, bare.* $4 \times 5.670 \times 10^{-8} \times 283^3 = 5.14$. The bottom line is $2/0.83 - 1 = 1.41$. So $h_\mathrm{r} = 3.65$ W/(m² K). This is more than twice what the air carries.

*Radiation, with the film.* The bottom line is $1/0.83 + 1/0.03 - 1 = 33.5$. So $h_\mathrm{r} = 0.153$.

*The window.* The two ways add, and then the resistances add. Bare: $1/(3.65 + 1.56) = 0.192$, with 0.17 it is 0.362 m² K/W. Its inverse is $U_\mathrm{w} = 2.8$ W/(m² K). With the film: $1/(0.153 + 1.56) + 0.17 = 0.753$, and $U_\mathrm{w} = 1.3$.

*The heat.* $2.76 \times 1.5 \times 20 = 83$ W, and $1.33 \times 1.5 \times 20 = 40$ W.

*Back.* The film takes away half of the loss. What is left goes through the air, and the film can do nothing about that.
:::

Do real windows agree? A group in Zurich measured old and new windows that were still in their houses. A window of 1967 with 12 mm of gap and no film had 2.57 W/(m² K). A window of 1995 with a film and 18 mm of gap had 1.16 [@mayrhofer2026]. In such modern windows the gap may hold argon instead of air. It carries less heat, and with 0.017 W/(m K) our window comes down from 1.33 to 1.01.

## A film that one cannot see {#sec:lum-silver}

The film has a job with two halves. It must be a mirror at 10 µm and clear at 0.5 µm. Silver is a mirror at both. How can it be made clear?

First, by making it thin. A layer of 10 nm throws back 96 percent of the radiation at 10 µm. Of green light it lets 66 percent pass. The half with the heat is done, and the half with the light is not. A window that keeps back a third of the daylight fails in its first job.

Second, by giving it neighbours. Put a clear layer with a large index on both sides of the silver, about 40 nm thick. Now light is thrown back at several faces, one close behind the other. The waves that come back meet crest on trough, and they cancel. What does not come back must go through. In our calculation, with perfect smooth layers of an index of 2.0 on glass, 98 percent of green light passes. At 10 µm the stack still throws back 96 percent. So its emissivity is about 0.04.

| Wavelength | Passes through bare silver, 10 nm | Passes through silver between two layers |
| --- | ---: | ---: |
| 0.45 µm, blue | 76 % | 97 % |
| 0.55 µm, green | 66 % | 98 % |
| 0.65 µm, red | 57 % | 96 % |
| 1.5 µm, infrared of the sun | 19 % | 28 % |
| 10 µm, heat of the room | 1 % | 1 % |

The table shows our calculation for ideal films. Coats that one can buy reach an emissivity below 0.05 [@vijayalakshmi2026]. The double window with such a film in Zurich lets 75 percent of the visible light through, and the bare one 83 [@mayrhofer2026].

The silver is soft, and it tarnishes. So the film sits on a face *inside* the gap, where no hand and no rain reach it. On which of the two inner faces it sits makes no difference for the loss in winter: @eq:lum-gap-of-a-window stays the same when you exchange $\epsilon_1$ and $\epsilon_2$.

Which window is best, then? This is no question until you name the job. For a cold house in the north the sun in winter is welcome, and the film should let its infrared in. For an office in a hot town it should keep the infrared of the sun out as well. More than half of the energy of the sun comes as light that we do not see, most of it infrared. So one can throw it back and keep the daylight. The same silver does both jobs, with other layers around it.

::: check chk:lum-window
1. Why does the film of silver not help against the heat that goes through the air?
2. Both faces in the gap get a film of $\epsilon = 0.03$. The radiation falls from 0.153 to 0.078 W/(m² K). Is the second film worth its price?
3. The gap is made empty, with no air at all. Which way is left, and what does the window with one film reach?
4. Why can you not see by looking at the glass that there is a film on it? Where would you look for it?
:::
