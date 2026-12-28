---
title: The crack decides
---

The window with its crack is still in the frame. The stress at the end of the crack is enormous, and the glass does not care. Griffith had the same riddle on his desk, and he asked in another way. Not "how large is the stress?", but "*who pays if the crack gets longer?*"

## Two accounts {#sec:tou-two-accounts}

A crack that grows makes new surface, and surface costs energy. It has to come from somewhere. Look at the plate. It has been pulled, so it is a loaded spring, with $\sigma^2/2E$ in every cubic metre (@eq:tou-spring-energy). When the crack opens, the glass beside it can no longer be pulled across the gap. This part of the spring relaxes and gives its energy back.

So there are two accounts. How does each of them grow with the length of the crack?

*The cost.* The crack has the length $2a$, and the plate has the thickness $t$. Let $G_\mathrm{c}$ be the energy that one square metre of crack costs. The bill is $2a\,t\,G_\mathrm{c}$. Twice the length costs twice as much.

*The gain.* The relaxed part reaches about as far into the plate as the crack is long. So take a disc with the radius $a$. Its volume is $\pi a^2t$, and with $\sigma^2/2E$ in each cubic metre it gives back about $\pi a^2t\,\sigma^2/2E$. Twice the length brings *four times* as much.

::: figure fig:tou-energy-of-a-crack {fig=m3-04-energy-of-a-crack width=1}
Cost and gain for a crack in glass that is pulled with 50 MPa. The sum has a top. Left of it, growing costs more than it brings. Right of it, the crack pays for itself.
:::

A straight line and a parabola: at first the line wins, and in the end the parabola. That is the whole secret of @fig:tou-energy-of-a-crack. A short crack cannot afford to grow. A long one earns more with each step than the step costs, and it runs.

::: derivation der:tou-griffith (How long is too long?)
Our disc was a guess. Griffith worked out the exact gain for a thin plate, and it is just twice our guess: $\pi a^2t\,\sigma^2/E$ [@wikipediafracturemechanics2026]. The sum of both accounts is
$$ U(a) = 2a\,t\,G_\mathrm{c} - \frac{\pi a^2\,t\,\sigma^2}{E} . $$

*The top* is where the slope is zero:
$$ \frac{\mathrm{d}U}{\mathrm{d}a} = 2t\,G_\mathrm{c} - \frac{2\pi a\,t\,\sigma^2}{E} = 0 . $$

*Solve for the length.* The thickness and the factor 2 drop out:
$$ a_\mathrm{c} = \frac{E\,G_\mathrm{c}}{\pi\sigma^2} . $$ {#eq:tou-griffith}

*Or put what belongs to the load on one side* and what belongs to the material on the other:
$$ \sigma\sqrt{\pi a} = \sqrt{E\,G_\mathrm{c}} . $$ {#eq:tou-balance}
:::

*Read it.* On the right there are only numbers of the material. On the left there are the stress and the length of the crack, and only their combination counts. Four times the crack halves the stress that the part can bear. Griffith cut cracks into glass and pulled, and the product of the stress and the root of the length was nearly the same each time [@wikipediafracturemechanics2026].

## A number for the material {#sec:tou-toughness}

::: definition def:tou-fracture-toughness (Fracture toughness) {lean="none: a definition of a measured quantity"}
For a crack with the half length $a$ in a wide plate under the stress $\sigma$ we write
$$ K = \sigma\sqrt{\pi a} . $$ {#eq:tou-k}
The crack runs when $K$ reaches the **fracture toughness** $K_\mathrm{Ic}$ of the material. It belongs to the energy that a crack costs:
$$ K_\mathrm{Ic}^2 = E\,G_\mathrm{c} . $$ {#eq:tou-k-and-g}
:::

The unit looks odd: MPa m$^{1/2}$, a stress times the root of a length. You get used to it. The small Roman one stands for the simplest way to open a crack, straight apart.

Two remarks for honest work. In a part that is not a wide plate, a factor for the shape comes in. For a crack from the edge with the *depth* $a$ it is a little above 1. In this chapter we set it to 1.

::: example ex:tou-crack (The crack that a part can live with)
*The question.* A pane of glass and a sheet of an aluminium alloy are pulled. Glass has $K_\mathrm{Ic}\approx\qty{0.75}{MPa.m^{1/2}}$. For aluminium the table gives 14 to 28, and we take 24 [@wikipediafracturetoughness2026]. These numbers are an orientation. They tell the size of a crack, and nobody builds with them. How long may a crack be?

*Turn the equation round.* From @eq:tou-k, $a = \dfrac{1}{\pi}\Bigl(\dfrac{K_\mathrm{Ic}}{\sigma}\Bigr)^2$.

*The glass* at 50 MPa: $0.75/50 = 0.015$, squared 0.000225, divided by $\pi$: $\qty{0.000072}{m} = \qty{72}{µm}$. That is a scratch you do not see.

*The aluminium* at 274 MPa, where the first bar of the class yields: $24/274 = 0.0876$, squared 0.00767, divided by $\pi$: 2.4 mm.

*Look back.* The aluminium bears five times the stress *and* a crack thirty times as long. A scratch of a tenth of a millimetre is a disaster for the pane and nothing for the sheet.
:::

And the window in its frame? For a crack of 20 mm and 1 MPa, @eq:tou-k gives $K = 1\times\sqrt{\pi\times0.010} = \qty{0.18}{MPa.m^{1/2}}$. That is a quarter of what the glass needs. The crack stays, and the riddle of @sec:tou-riddle is solved. But do not trust it: a gust of wind, a slammed door or only time can be enough (@sec:tou-look-ahead).

::: figure fig:tou-crack-against-stress {fig=m3-04-crack-against-stress width=1}
The largest crack that stays, from @eq:tou-k. On these axes each material is a straight line, and its toughness only shifts the line. Toughness from a table that serves as an orientation [@wikipediafracturetoughness2026].
:::

## What does a crack cost? {#sec:tou-cost-of-a-crack}

::: example ex:tou-energy (Glass and metal pay different prices)
*The question.* How much energy does one square metre of crack cost?

*Turn @eq:tou-k-and-g round:* $G_\mathrm{c} = K_\mathrm{Ic}^2/E$.

*Glass:* $(0.75\times10^6)^2/(70\times10^9) = \qty{8}{J/m^2}$.

*Aluminium alloy:* $(24\times10^6)^2/(70\times10^9) = \qty{8200}{J/m^2}$.

*Steel* with 50 MPa m$^{1/2}$ and 200 GPa: 12,500 J/m².

*Look back.* Glass and aluminium have the same modulus. But the crack in the metal costs a *thousand* times more.
:::

Is this the surface energy? The two new faces of glass cost about 2 J/m² together [@wikipediafracturemechanics2026]. So glass already pays a little more than its bill for surface. In the metal the surface is a thousandth of the bill, and nearly all the energy goes elsewhere. Where? At the end of the crack the stress is far above the yield strength. The metal there does what a metal does. It flows. Rows of atoms glide, the sharp end becomes round, and each step of the crack has to pull a piece of metal along until it tears. Irwin and his colleagues saw this in the time of the Second World War and put it into the balance [@wikipediafracturemechanics2026].

So a crack is stopped in a metal because the metal is *not too strong*. If you harden a steel, its yield strength goes up, the flow at the end of the crack gets smaller, and the toughness often goes down. A file is hard, and it snaps.

::: remark rem:tou-yield-or-crack (Which comes first?)
A bar without cracks yields at $\sigma_\mathrm{y}$. A crack runs at $K_\mathrm{Ic}$. Both happen at the same stress when
$$ a^\ast = \frac{1}{\pi}\Bigl(\frac{K_\mathrm{Ic}}{\sigma_\mathrm{y}}\Bigr)^2 . $$
A crack shorter than this does no harm: the metal gives way first, and you *see* it. For the aluminium above $a^\ast$ is 2.4 mm. For a steel with 50 MPa m$^{1/2}$ and a yield strength of 390 MPa it is 5.2 mm. Close to $a^\ast$ our simple equation is not exact, for the flow then reaches far into the part.
:::

## Griffith's threads {#sec:tou-griffiths-threads}

Now we can read the strange numbers from the start of the chapter. Here are all twenty.

::: figure fig:tou-griffiths-fibres {fig=m3-04-griffiths-fibres width=1}
Strength of glass against its thickness, measured by Griffith [@griffith1921], as printed again in [@katz2000]. Both axes have powers of ten.
:::

If glass has no strength of its own but only a toughness, then each strength is a *message about a crack*.

::: example ex:tou-fibre (Read the crack from the strength)
*The question.* The rod of 1.02 mm broke at 172 MPa and the thinnest thread, 3.3 µm, at 3,385 MPa. How deep was the worst crack in each one?

*The rod:* $a = \dfrac{1}{\pi}\Bigl(\dfrac{0.75}{172}\Bigr)^2 = \qty{6.1e-6}{m}$, six thousandths of a millimetre.

*The thread:* $a = \dfrac{1}{\pi}\Bigl(\dfrac{0.75}{3385}\Bigr)^2 = \qty{1.6e-8}{m}$, or 16 nm. That is a row of about sixty atoms.

*Look back.* Compare with the thickness. In the rod the crack takes 0.6 percent of it, in the thread 0.5 percent. A thread of 3.3 µm *cannot* have a crack of 6 µm. It is strong because there is no room in it for a large mistake.
:::

::: figure fig:tou-thin-means-short {fig=m3-04-thin-means-short-cracks width=1}
A rod and a thread, and the crack that each strength tells of. The two pictures have scales that differ by three hundred.
:::

Test the idea on the whole row. If the worst crack always took the same share of the thickness $d$, then $\sigma\propto1/\sqrt d$, and the points would lie on a line with the slope $-\tfrac12$. The best line through all twenty has the slope $-0.59$, and without the rod it is $-0.73$. So the threads gain a little more than the idea says. @lab:tou-griffith-fibres lets you find this out yourself.

::: note {for=history}
Griffith worked with short pieces of glass in the air of the room, and he saw that threads get weaker when they lie about. A later reader of his table finds it surprising that the strength climbs so smoothly. Threads of glass made with care have either no damage, and then they are strong whatever their thickness, or they have been touched and are weak. Perhaps the old threads had aged [@katz2000]. The rule "thin is strong" is about how much damage there is, and not about a power of small things.
:::

## A look ahead {#sec:tou-look-ahead}

Our balance knows two answers: the crack stays or it runs. Real life has a third one. In damp air water helps to cut the bonds at the end of a crack in glass, and under a load that comes again and again a crack in a metal takes a tiny step each time. Then a crack that was short enough on Monday is too long a year later. Chapter 13 is about that.

::: figure fig:tou-check-which-crack {fig=m3-04-check-which-crack width=1}
For check question 1. Three plates of the same alloy, each with one crack.
:::

::: check chk:tou-the-crack-decides
1. Which of the plates A, B and C in @fig:tou-check-which-crack holds? Which one is nearest to its limit among those that hold?
2. A crack in a pane grows to four times its length. By what factor does the stress go down that the pane can bear?
3. Why does the thickness of the plate drop out in @der:tou-griffith? Say it in words, without the equation.
:::
