---
title: The Road to the Penguins
---

## A world with three boxes {#sec:mvl-small-world}

Now we have everything for the closed room on the first page. We make it as large as a square kilometre.

*The small world.* One square kilometre of the earth, with one kilometre of air above it. Seven tenths of the ground are water, ten metres deep, and three tenths are soil, of which we count the upper 15 centimetres. That gives $10^{9}$ m³ of air, $7\times 10^{6}$ m³ of water and $6.75\times 10^{7}$ kg of soil with 2 percent organic carbon. We put a substance in, shut the lid and wait until nothing changes any more. Nothing is taken apart, and no wind blows. The world is invented, and its sizes are not far from those of the earth.

::: derivation der:mvl-three-boxes (Where is it?)
Let the concentration in the water be $c$. Then the other two follow from their ratios:

- in the air $K_\mathrm{aw}c$ in each cubic metre, so $K_\mathrm{aw}V_\mathrm{a}\,c$ in all of it;
- in the water $V_\mathrm{w}\,c$;
- in the soil $K_\mathrm{d}M_\mathrm{s}\,c$, where $M_\mathrm{s}$ is the mass of the soil.

Add the three. The unknown $c$ stands in each term, so it falls out of the *share*:
$$ \text{share of the air} = \frac{K_\mathrm{aw}V_\mathrm{a}}{K_\mathrm{aw}V_\mathrm{a} + V_\mathrm{w} + K_\mathrm{d}M_\mathrm{s}}, $$ {#eq:mvl-shares}
and in the same way for the other two. You did not need to know how much was put in. You exchanged each box for the water that would hold as much, as in @sec:mvl-size-counts.
:::

::: lean der:mvl-three-boxes
**A computer checked this.** Lean checked the share of the air as it stands here. It also checked it for any number of boxes: the total amount falls out of each share, and the shares add up to 1. That each box holds an amount proportional to $c$ went in as it is. This needs a closed room and enough time.
:::

::: example ex:mvl-small-world (DDT and benzene in the small world)
Take DDT with $K_\mathrm{aw} = 3.4\times 10^{-4}$ and $K_\mathrm{d} = 3030$ L/kg, and benzene with $K_\mathrm{aw} = 0.22$ and $K_\mathrm{d} = 1.4$ L/kg. Where are they?

A guess first: look at what you wrote on the first page.

The sum, in millions of cubic metres of water. Take care with the soil: 1 L/kg is 0.001 m³/kg.

| | DDT | benzene |
| --- | ---: | ---: |
| air, $K_\mathrm{aw}V_\mathrm{a}$ | 0.34 | 224 |
| water, $V_\mathrm{w}$ | 7.0 | 7.0 |
| soil, $K_\mathrm{d}M_\mathrm{s}$ | 204 | 0.096 |
| sum | 212 | 231 |
| share of the air | 0.16 % | 96.9 % |
| share of the water | 3.3 % | 3.0 % |
| share of the soil | 96.5 % | 0.04 % |

*What this means:* you look for benzene in the air and for DDT in the soil, and in the pond you find some of both. If you chose these two on the first page, you were right. But read the first share of DDT again. It is not zero.
:::

::: figure fig:mvl-small-world {fig=e2-02-small-world width=1}
The small world after a long time, with the shares of DDT and of benzene in its three boxes. Computed in @ex:mvl-small-world. The boxes are not to scale.
:::

*Which constant did we take?* The profile gives $8.3\times 10^{-6}$ atm m³/mol for the volatility of DDT, and this makes $K_\mathrm{aw} = 3.4\times 10^{-4}$. The value that we took from the collection of Sander for @fig:mvl-kaw-ladder makes $4.5\times 10^{-4}$. The two differ by a third. With the second one the share of the air is 0.21 percent in place of 0.16. Nobody who measures such a molecule is surprised by this, and nothing in this section depends on it.

This is the simplest world that one can build. Such worlds with some more boxes are used when a new substance is judged, before anybody makes a tonne of it. They need the same four numbers.

::: figure fig:mvl-where-does-it-end {fig=e2-02-where-does-it-end width=1 interactive=where-does-it-end}
The largest box of the small world for each pair of ratios, with five of our molecules on the map. Move the point, and read the three shares. Computed with @eq:mvl-shares.
:::

## A small share, a large road {#sec:mvl-small-share}

Sixteen hundredths of a percent. This is the place where most people stop and say: so it does not evaporate, it stays in the field.

Now open the lid. A wind of ten metres in a second crosses the square kilometre in a hundred seconds. It takes the air with it, and with the air those 0.16 percent. What happens in the soil? Its balance is broken. Some molecules leave the soil and fill the new air. The wind takes them too. Then come the next hundred seconds.

If the soil could fill the air at once each time, half of the DDT would be gone in twelve hours. It is not so fast, by far. A molecule must first get free from the inside of a grain and find its way up between the grains, and this takes weeks, months and years. The half-lives in @sec:mvl-range told us so. But look at what the sum has shown. *The share in the air says that the door is open. How fast they go through is another number.* A small share is no wall. It is a small door that stands open day and night.

::: figure fig:mvl-small-share {fig=e2-02-small-share-large-road width=1}
How a molecule that is found in the soil gets to the ice. It gets up into warm air, travels, comes down where it is cold, waits, and gets up again. Each stop can last for years, and each flight for days. A drawing.
:::

*How far does it get?* From 30° south, where there are fields, to the coast of Antarctica at 65° south it is about 3900 kilometres. A steady wind of 10 m/s needs four and a half days for them. No wind blows straight for so long, so take it as the shortest time. Does the molecule live that long? For the vapour the profile estimates a half-life of 37 hours, because of the OH in the air. After 108 hours 13 percent are left. The profile adds that about one half of the DDT in the air sits on particles, and that there it can travel far [@atsdrddt2022].

How good is this estimate? Scheringer and his colleagues put such short lifetimes into models of the whole earth and compared with what is found far away from all sources. For several pesticides with chlorine the two hardly fit together [@scheringer2004]. The molecules arrive, so they probably last longer than the estimate says. It is a good example for the ledger. The arrival is measured. The lifetime was calculated.

*And why does it stay there?* You know the pump. At 0 °C the ratio of air and water is nine times smaller than at 25 °C. A molecule that comes down on cold water, on snow or on ice gets up again much less often. In the warm world it hops, and in the cold world it sits. The profile calls this global distillation [@atsdrddt2022].

Do not make too much of it. The wind does not carry most of the DDT to the poles. Wania and Su studied this for another family of molecules with chlorine, the PCBs. Their model gives the patterns that are measured in the north, and in it only a small part of the PCBs of the world has moved there [@waniasu2004]. A small part of a large amount is enough.

## The end of the road {#sec:mvl-penguin}

Now tell the whole way, each step with its number.

1. A molecule of DDT lies in the soil of a warm field. Most of its time it is held, because $K_\mathrm{d}$ is 3000 L/kg.
2. For a moment it is in the air between the grains, because $K_\mathrm{aw}$ is small and not zero. The wind takes it.
3. It flies for days. Of the vapour 13 percent get through, and more of what sits on dust.
4. It comes down with snow. It is cold, and it hardly gets up again.
5. In the sea it goes from the water into everything that has fat in it, because $K_\mathrm{ow}$ is eight million. Small animals are eaten by larger ones, and the penguin eats those.
6. In its fat the molecule stays, because it does not dissolve in water, and what does not dissolve in water is hard to get rid of. And it lasts.

Take one of these numbers away, and the penguin is clean. With $K_\mathrm{aw} = 10^{-9}$ it never gets up. With $K_\mathrm{ow} = 1$ it stays in the sea, too thin for anybody to find. With a half-life of one day it does not arrive. It takes all of them together.

And there the story takes a turn. Heidi Geisz and her colleagues measured DDT and its product DDE in Adélie penguins at the western coast of the Antarctic Peninsula [@geisz2008]. DDT that is fresh from a field has much DDT and little DDE, and old DDT has it the other way round. Since 1964 the ratio had fallen, so the DDT in the penguins of 2004 to 2006 was old. But the sum of the two had *not* fallen for more than thirty years. Old DDT, and no less of it. From where?

They thought of the ice. Snow that fell in the years of the spraying became glacier. Now the glaciers melt, and the meltwater runs into the sea with what the snow brought. Geisz and her colleagues estimate that it is 1 to 4 kilograms a year along this coast. For one year in the whole world the profile has a use of 6553 tonnes, in 2011 [@atsdrddt2022].

A few kilograms. It is less than a millionth of what was used in the world in that one year. But it goes into a narrow strip of sea, where the penguins eat. The ice was a box with a long residence time, and we had forgotten about it. Something like it was seen in the Alps. In two Italian lakes below glaciers the DDT in mussels was in 2005 more than 150 times as high as in 2003, long after the ban of 1978, and the authors think that meltwater was the main cause [@bettinetti2008].

DDT is not forbidden everywhere. In some countries it is still allowed on the inner walls of houses against the mosquitoes that carry malaria [@atsdrddt2022]. There, two goods stand against each other, and a formula does not weigh them. What the formula can say is where the molecule will be later.
