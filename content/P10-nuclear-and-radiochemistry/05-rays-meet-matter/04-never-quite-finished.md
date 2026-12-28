---
title: Never Quite Finished
---

Send a hundred photons of 662 keV into water, all along one line. After one centimetre 8 of them are missing. After the second centimetre 8 more, you would say, and in the thirteenth there would be none left. Try it, and in the thirteenth centimetre you still find 36. *A photon does not know how far it has come.*

## A lottery in centimetres {#sec:rys-lottery}

A nucleus has no age (@sec:dec-no-age). It decays in the next second with a fixed chance, and nothing that was before matters. From this one sentence comes the whole law of decay (@law:clk-exponential). A photon in water is in the same case. It has no fuel that runs down and no wound that gets worse. In each thin layer it has the same small chance to meet its end, and until then nothing has happened to it at all.

So take the law and change one letter. In place of the seconds stand centimetres.

::: law law:rys-attenuation (A beam behind a layer) {lean="none: the exponential law of decay with a depth in place of a time"}
Of a narrow beam of photons with one energy, $I_0$ of them for each second, the number that passes a layer of the thickness $x$ without any event is
$$ I = I_0\,e^{-\mu x} = I_0\,e^{-(\mu/\rho)\,\rho x} . $$ {#eq:rys-attenuation}
$\mu$ is the *attenuation coefficient*, the chance of an event for each centimetre in a thin layer. $\rho$ is the density. $\mu/\rho$ belongs to the element and to the energy of the photon, and it does not ask whether the material is a powder, a liquid or a block.
:::

::: proof
Cut the layer into $n$ thin ones, each of the thickness $x/n$. In each of them the chance of an event is $\mu x/n$, and the chance to pass is $1-\mu x/n$. The photon must pass them all, so its chance is $(1-\mu x/n)^n$. For thinner and thinner layers this becomes $e^{-\mu x}$.
:::

You know this law from coloured water. There a glass of dye takes a share of the light, and a second glass takes the same share of what is left (@law:bee-beer-lambert). It is the same lottery with photons of other energies. And why do we write $\mu/\rho$ with a density behind it? For the reason of @sec:rys-straight-on. A gram meets the beam with the same number of electrons whether it is spread out or pressed together.

## The layer that halves {#sec:rys-half-layer}

::: definition def:rys-half-value-layer (Half-value layer) {lean="none: a definition"}
The **half-value layer** $d_{1/2}$ is the thickness of a material that lets half of a narrow beam pass. It is
$$ d_{1/2} = \frac{\ln 2}{\mu} . $$ {#eq:rys-half-layer}
:::

We say *half layer* for short. It is the half-life of the photon, measured with a ruler. @fig:rys-hundred shows a hundred photons at their first four half layers.

::: figure fig:rys-hundred {fig=p10-05-photons-in-layers width=1 interactive=rys-photons-in-layers}
A hundred photons at four layers, each one half layer thick. Chance has decided for each photon, in a model with a fixed start. You expect 50, 25, 12 or 13 and 6 behind the layers, and chance gives numbers close to that.
:::

::: figure fig:rys-half-layers {fig=p10-05-half-layers-of-two-materials width=1}
Half layers of water and lead for photons of four energies, on a scale in steps of ten. Computed from Table E.
:::

| Photon from | Energy, keV | $\mu/\rho$, water | half layer | $\mu/\rho$, lead | half layer |
| :-- | ---: | ---: | ---: | ---: | ---: |
| technetium-99m | 140.5 | 0.154 | 4.5 cm | 2.37 | 0.26 mm |
| a positron at its end | 511 | 0.0960 | 7.2 cm | 0.156 | 3.9 mm |
| caesium-137 | 661.7 | 0.0858 | 8.1 cm | 0.110 | 5.5 mm |
| potassium-40 | 1461 | 0.0583 | 11.9 cm | 0.0530 | 11.5 mm |

Table: *Table E.* $\mu/\rho$ in cm²/g, each value asked from the database of the National Institute of Standards and Technology [@nistxcom2026], and half layers for water of 1.00 g/cm³ and lead of 11.35 g/cm³ [@hubbell2004].

Read the table from top to bottom. A photon with more energy gets further, in both materials. Now read it from left to right. For the photon of potassium a gram of water and a gram of lead do nearly the same. For that of technetium a gram of lead does fifteen times as much. @sec:rys-who-rules will say why.

::: example ex:rys-ten-centimetres (Through ten centimetres of water)
*Question.* How much of a narrow beam of 140.5 keV passes 10 cm of water, and how much of a beam of 511 keV passes 20 cm?

*Work.* For the first, $\mu x = 0.154\times1.00\times10 = 1.54$, and $e^{-1.54} = 0.21$. For the second, $\mu x = 0.0960\times20 = 1.92$, and $e^{-1.92} = 0.15$.

*Check.* Count half layers. Ten centimetres are $10/4.5 = 2.2$ of them, and $0.5^{2.2} = 0.22$. Twenty are $20/7.2 = 2.8$, and $0.5^{2.8} = 0.14$. The small differences come from the rounding.

*What it means.* This was the question of the first page. *About a fifth.* A body is mostly water, so a picture from the inside is made with the few photons that got out as if nothing had happened. It is enough. If your guess was "nothing", you thought of the alpha particle.
:::

::: example ex:rys-lead (Behind one centimetre of lead, and behind five)
*Question.* How much of the 662 keV photons of caesium-137 pass 1 cm of lead, and how much pass 5 cm?

*Work.* $\mu = 0.110\ \mathrm{cm^2/g}\times\qty{11.35}{g/cm^3} = 1.25$ for each centimetre. Behind one centimetre there are $e^{-1.25} = 0.29$ of them. Behind five there are $0.29^5 = 0.0019$, or 0.19 percent.

*Check.* Five centimetres are $50/5.5 = 9.1$ half layers, and $0.5^{9.1} = 0.0018$.

*What it means.* Five centimetres of lead stop 99.8 percent. Two of a thousand still come through, and no thickness makes this number zero.
:::

## A wall or a lottery {#sec:rys-wall-or-lottery}

::: figure fig:rys-wall {fig=p10-05-wall-or-lottery width=1 interactive=rys-wall-or-lottery}
How many particles are left at each depth in water, for an alpha particle of 5.49 MeV and for photons of 662 keV. The scales are different: micrometres for the one, centimetres for the other.
:::

Both curves of @fig:rys-wall start at one hundred percent. The first stays there and falls off like the edge of a table. For alpha particles the word *range* makes sense: behind it, nothing. The second begins to fall at once and never lands. After ten half layers a thousandth is left, after twenty a millionth. Between "a millionth" and "nothing" there is a difference, and it is the difference between an honest sentence about a shield and a comfortable one.

:::: misconception mis:rys-thick-enough (Behind enough lead nothing comes through)
*"The wall is thick enough, so behind it the number is zero."*

::: figure fig:rys-thick-enough {fig=p10-05-error-thick-enough width=1}
Two notices behind the same wall of ten half layers. Only the lower one is true.
:::

This is the thought of a wall and a ball. For alpha it is right (@sec:rys-wall-or-lottery). For photons ask *which share* comes through, and then *whether so little matters*. If the background brings a hundred counts in the same time, one more is lost among them. That is a good reason to stop building. "Zero" is none.
::::

::: misconception mis:rys-strong-one (What stops the strong one stops the weak one)
*"Paper stops the ray with 5.49 MeV, so it will stop one with 0.66 MeV for sure."* Energy says how much a ray *has*. It does not say how fast it is *spent*. An alpha particle pays about 0.9 MeV for its first centimetre of air. A photon of 662 keV has a chance of 1 in 11,000 to pay anything there. Before you compare two rays, ask first whether they have a charge (@sec:rys-and-the-photon).
:::

## Narrow and broad {#sec:rys-narrow-and-broad}

In @law:rys-attenuation there are two words that are easy to miss: *narrow* and *without any event*. A photon that has an event is not always gone. Often it has only changed its direction and lost a part of its energy, and it flies on (@fig:rys-narrow).

::: figure fig:rys-narrow {fig=p10-05-narrow-and-broad width=1}
Left, a narrow beam. A photon that is thrown aside misses the counter. Right, a broad beam. For each photon that is thrown out of its way another one is thrown into it.
:::

With a narrow beam it leaves the line and never reaches the counter. Behind a wide wall in a wide beam it can still come out at the back, at some other place, and hit somebody there. We played this through in a model, with 60,000 photons of 662 keV on a wide slab of water:

| Water | Without any event | All that come out at the back |
| ---: | ---: | ---: |
| one half layer, 8.1 cm | 50 percent | 82 percent |
| two, 16.2 cm | 25 percent | 64 percent |
| four, 32.3 cm | 6 percent | 33 percent |

Table: A model by chance, with photons that are scattered or taken as in @sec:rys-one-takes-a-part.

*Behind four half layers there are five times as many photons as the formula says.* They are weaker ones, with less than half the energy in the mean. But they are there. Whoever computes the wall of a room with @law:rys-attenuation computes it too thin. This is one reason, and not the only one, why real shields are the work of trained people with measured tables.

:::: check chk:rys-how-much
::: figure fig:rys-check-share {fig=p10-05-check-how-much-passes width=1}
The share of a narrow beam behind a layer, for two materials. The upright scale goes in steps of ten.
:::

1. Read both half layers in @fig:rys-check-share.
2. How thick must a layer of material A be so that one percent passes?
3. A shield lets 10 percent through. You put the same shield behind it once more. How much passes both?
4. Somebody measures the half layer in a broad beam. Will it come out too large or too small?
::::
