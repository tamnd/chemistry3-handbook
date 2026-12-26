---
title: The film gets a name
---

You hold a warm bottle under the tap. The water carries the heat away. How much heat? You know the temperature of the glass and the temperature of the water. You do not know the thickness of the layer that holds the heat back.

## Divide by what you can measure {#sec:cnv-divide}

For a still layer the flux is $J_q = \lambda\,\Delta T/\delta$. In a stream you cannot put a ruler to $\delta$. But you can measure the flux $J_q$ with a thermometer and a clock, and you can measure the difference $\Delta T$ between the wall and the water far from it. So divide the one by the other, and give the result a name.

::: definition def:cnv-heat-transfer-coefficient (Heat transfer coefficient) {lean="none: a definition"}
The **heat transfer coefficient** $h$ of a wall in a fluid is the heat flux for each degree of difference between the wall and the fluid far from it:
$$ h = \frac{J_q}{T_\mathrm{wall} - T_\mathrm{fluid}} . $$ {#eq:cnv-h}
Its unit is W/(m² K).
:::

This is no law of nature. It is a division, and it always works. A law would say how large $h$ is, and that is the work of the next three sections. One warning on the sign: Volume T1 writes $h$ for the enthalpy of one kilogram. In this volume $h$ is always the heat transfer coefficient.

For molecules we do the same. The flux is now a number of moles, and the difference is one of concentration.

::: definition def:cnv-mass-transfer-coefficient (Mass transfer coefficient) {lean="none: a definition"}
The **mass transfer coefficient** $k$ is the molar flux for each unit of difference in concentration between the surface and the fluid far from it:
$$ k = \frac{J}{c_\mathrm{surface} - c_\mathrm{fluid}} . $$ {#eq:cnv-k}
Its unit is m/s.
:::

The unit of $k$ is that of a speed. You can take it as one. It is the thickness of the layer of fluid that is emptied or filled in one second. With $h$ you get the same picture when you divide by $\rho c_p$, the heat that a cubic metre takes for one degree.

## As if a still film lay on the wall {#sec:cnv-as-if}

A coefficient of 2900 W/(m² K) says little to most people. A thickness says more. So ask: how thick would a *still* layer be that lets exactly as much heat through? For heat it is $\lambda\,\Delta T/\delta = h\,\Delta T$, and for molecules $D\,\Delta c/\delta = k\,\Delta c$. This gives
$$ \delta = \frac{\lambda}{h} \quad\text{for heat}, \qquad \delta = \frac{D}{k} \quad\text{for molecules}. $$ {#eq:cnv-film}

::: figure fig:cnv-film-as-if {fig=t2-05-film-as-if width=1}
The temperature near the wall of a pipe with water of 20 °C at 0.8 m/s, the wall 10 °C warmer. The bent line is computed with a common model of the layers at a wall. The straight line is the film that carries as much heat. In this model it is 0.16 mm thick. The measured curve of @sec:cnv-correlation gives 0.21 mm.
:::

No such film lies on the wall. The real temperature falls along a bent line, steep at the wall and then flatter and flatter (@fig:cnv-film-as-if). The film is a picture for a number: "as if a still layer of 0.2 mm lay on the wall". The picture is good because the slope *at* the wall is the true one, and the slope at the wall is what makes the flux.

::: example ex:cnv-film-and-back (From a coefficient to a film and back)
Air at a window inside a room has $h$ = 8 W/(m² K), and $\lambda$ = 0.026 W/(m K) for still air. The film is
$$ \delta = \frac{\qty{0.026}{W/(m.K)}}{\qty{8}{W/(m^2.K)}} = \qty{0.0033}{m} , $$
about 3 mm. In a pipe with water at 0.8 m/s, $h$ is 2900 W/(m² K) and $\lambda$ = 0.60 W/(m K). There the film is 0.21 mm.

Now go back. The bottom of a pot gives 6 W to each square centimetre of soup, that is 60,000 W/m², and it is 30 °C warmer than the soup. So $h = 60000/30$ = 2000 W/(m² K). Soup is mostly water, and the film is 0.3 mm.

*Look back.* A film in air is measured in millimetres, a film in moving water in tenths of a millimetre. If you get a film of a metre or of a nanometre, look for a slip in the units.
:::

## One water, four values {#sec:cnv-four-values}

It is easy to think that $h$ belongs to the water, as the density does. Look at four values from one table in a textbook [@lienhard2024] and from the pipe that this chapter uses.

::: figure fig:cnv-same-water-four-values-of-h {fig=t2-05-same-water-four-values-of-h width=1}
The same liquid at four walls. The axis goes in powers of ten. Three values are typical ones from a textbook, and the one for the pipe is computed in this chapter.
:::

At a warm pipe that lies in still water, $h$ is 570 W/(m² K). In a pipe of 25 mm at 0.8 m/s it is 2900. In a tea kettle, where bubbles tear the layer off the wall, it is 4000. In a pipe of 20 mm at 10 m/s it is 34,500. Water did not change its conductivity between the four. The *layer* changed, from 1 mm to 0.02 mm (@fig:cnv-same-water-four-values-of-h).

So a coefficient is not a property of a substance. It belongs to a substance *and* a flow *and* a shape. A table can give you $\rho$ and $\lambda$ of water. No table can give you "the $h$ of water".

::: figure fig:cnv-ladder-of-h {fig=t2-05-ladder-of-h width=1}
From air at rest to steam that falls on a cold wall as drops. The values are typical ones [@lienhard2024], and each can be wrong by a factor of two for your wall. The word on the right is the film that belongs to it.
:::

@fig:cnv-ladder-of-h has the whole ladder. Two steps are worth learning. Air at rest and air in a wind lie between 4 and 100, and water that flows lies in the thousands. So when a wall has air on one side and water on the other, the air side holds back nearly all, and nobody needs to know the $h$ of the water well.

## What the coefficient hides {#sec:cnv-hides}

A single number stands for all the eddies at a wall. Three questions belong to each value of $h$.

*Which difference?* In a pipe we take the wall and the mean temperature of the stream. At a wall in a room we take the air far from it. Another choice gives another $h$.

*At which place?* Near the mouth of a pipe the layer is still thin, and $h$ is larger there than farther in. Most tables give a mean over a long wall.

*Does the difference change the flow?* A warm wall makes the water beside it lighter, and the water rises. So for a fluid at rest $h$ grows when the wall gets warmer. In a fast stream from a pump it hardly changes. There the flux doubles when the difference doubles.

::: figure fig:cnv-check-film {fig=t2-05-check-film width=1}
Three walls with the same difference of 10 °C. The lines show the temperature in the water near the wall.
:::

::: check chk:the-film-gets-a-name
1. Which wall in @fig:cnv-check-film has the thinnest film, and which one gives off the most heat?
2. An oil has $\lambda$ = 0.14 W/(m K) and flows past a wall with $h$ = 70 W/(m² K). How thick is the film?
3. A colleague says: "The heat transfer coefficient of water is 3000." What do you ask?
4. Sugar leaves the surface of a crystal in stirred water with $k$ = 2.6 × 10⁻⁵ m/s. With $D$ = 5.2 × 10⁻¹⁰ m²/s, how thick is the film?
:::
