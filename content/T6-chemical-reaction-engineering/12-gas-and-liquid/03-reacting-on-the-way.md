---
title: Reacting on the way
---

So far the gas crossed the film first and reacted afterwards, somewhere in the open water. But why should it wait? If the reaction is fast, a molecule meets its partner while it is still in the film. Then a new question comes up, and it is the heart of this chapter. *Where in the tank does the reaction take place?*

## How thin is the film? {#sec:bub-how-thin}

::: example ex:bub-how-thin (Thinner than a hair)
*The question.* Oxygen in water at 25 °C has $D$ = 2.0 × 10⁻⁹ m²/s [@wikipediadiffusivity2026]. A tank has $k_\mathrm{m}$ = 1.0 × 10⁻⁴ m/s, a usual value for a bubble in water, and $a$ = 200 m²/m³. How thick is the film, and how much of the water is film?

*The thickness* of a still film is
$$ \delta = \frac{D}{k_\mathrm{m}} = \frac{\qty{2.0e-9}{m^2/s}}{\qty{1.0e-4}{m/s}} = \qty{2.0e-5}{m}, $$
or 20 µm. A hair of your head is several times as thick.

*The share.* A cubic metre has 200 m² of skin, and each has its film. All films together take $200\times2.0\times10^{-5}$ = 0.0040 m³. That is 0.4 percent of the mixture.

*Look back.* When a reaction takes place only in the films, 99.6 percent of the tank does nothing. You heat it, stir it and pay for it, and it stands beside the work.
:::

The film is a model, as you know from Chapter 10. No one can peel it off. Other models let small parcels of liquid come to the skin and leave again. They give nearly the same fluxes [@puxty2025], and the film has the easier sums.

## A race {#sec:bub-race}

Follow one molecule of the gas, A. It has gone through the skin and strays through the film. It needs a time of about $\delta^2/D$ to cross, here 0.2 s. On the way it can react. Its mean life is $1/k$. Which time is shorter?

::: figure fig:bub-where-it-happens {fig=t6-12-where-it-happens width=1}
Three films, seen from the side. The bubble is on the left, the bulk on the right. Each star is a molecule that has reacted. Slow: all of them get through and react far away in the bulk. Fast: none of them gets through.
:::

Exactly this race ran in a pore (@sec:pel-one-slice). There the number was called after Thiele. Here it carries the name of the Japanese chemical engineer Shirôji Hatta, who worked on it at Sendai around 1930 [@wikipediahattanumber2026].

::: definition def:bub-hatta-number (Hatta number) {lean="none: a definition"}
For a reaction of first order with the rate constant $k$ in a film of thickness $\delta$, the *Hatta number* is
$$ \mathrm{Ha} = \delta\sqrt{\frac kD} = \frac{\sqrt{kD}}{k_\mathrm{m}} . $$ {#eq:bub-hatta}
:::

There is a picture for it. The length $\sqrt{D/k}$ is about the way that a molecule gets before it reacts. So the Hatta number says how many such ways fit into the film. With Ha = 0.1 the film is much too thin to catch anyone. With Ha = 10 a molecule comes a tenth of the way, and it is gone.

If A reacts with a partner R that is there in plenty, use $k = k_2c_\mathrm{R}$, the pseudo first order that you know from Volume T5 and from Chapter 2.

## The curve in the film {#sec:bub-film-curve}

::: derivation der:bub-film-with-reaction (Uptake with a reaction in the film) {lean="none: a balance of a model film"}
*What we want.* The flux of A through the skin, when A reacts in the film with first order, and the bulk behind it is empty of A.

*The balance.* Let $x$ run from the skin into the liquid. Take a slice of the film. What diffuses in and does not diffuse out has reacted there. That is word for word the balance of the slab in @der:pel-slab:
$$ D\,\frac{\mathrm d^2c}{\mathrm dx^2} = k\,c . $$

*The two ends.* At the skin $c = c_\mathrm{s}$. At $x = \delta$ the bulk begins, and there $c = 0$. This is what is new. The pore was closed at its end, and its curve ended flat. The film is open at its end.

*The solution.* A function that gives itself back after two derivatives, and is zero at $x = \delta$, is the hyperbolic sine of the distance to that end:
$$ c = c_\mathrm{s}\,\frac{\sinh\!\left[\mathrm{Ha}\,(1 - x/\delta)\right]}{\sinh\mathrm{Ha}} . $$

*The flux at the skin* is $J = -D\,\mathrm dc/\mathrm dx$ at $x = 0$. The derivative of $\sinh$ is $\cosh$, and $D/\delta = k_\mathrm{m}$. So
$$ J = k_\mathrm{m}c_\mathrm{s}\,\frac{\mathrm{Ha}}{\tanh\mathrm{Ha}} . $$ {#eq:bub-flux}

*Test the ends.* For a small Ha, $\tanh\mathrm{Ha}\approx\mathrm{Ha}$, and the flux is $k_\mathrm{m}c_\mathrm{s}$. That is the plain film with an empty bulk, as in @ex:bub-most-oxygen. For a large Ha, $\tanh\mathrm{Ha}\approx1$, and
$$ J = k_\mathrm{m}c_\mathrm{s}\,\mathrm{Ha} = c_\mathrm{s}\sqrt{kD} . $$ {#eq:bub-fast}
The transfer coefficient has dropped out. $\square$
:::

::: definition def:bub-enhancement-factor (Enhancement factor) {lean="none: a definition"}
The *enhancement factor* $f_\mathrm{en}$ is the flux of a gas into a liquid with a reaction, divided by the largest flux without one, $k_\mathrm{m}c_\mathrm{s}$. For a first-order reaction and an empty bulk it is $f_\mathrm{en} = \mathrm{Ha}/\tanh\mathrm{Ha}$.
:::

Many books write $E$ for it. In this volume $E$ has enough to do.

::: figure fig:bub-film-with-reaction {fig=t6-12-film-with-reaction width=1 interactive=bub-film-with-reaction}
The concentration in the film for four Hatta numbers, with an empty bulk. A straight line means that nothing reacts on the way. The more it sags, the steeper it starts at the skin, and the more gas goes in. On screen a slider changes the Hatta number.
:::

Look at the start of the curves in @fig:bub-film-with-reaction. The flux through the skin is the slope there. A reaction in the film eats the gas close to the skin, so the curve must fall in a shorter way, and it is steeper. *The reaction pulls the gas in.*

## Three regions {#sec:bub-three-regions}

::: figure fig:bub-enhancement {fig=t6-12-enhancement width=1}
The enhancement factor against the Hatta number, both on scales of factors of ten. Up to about 0.3 nothing happens. From 3 on the curve is a straight line, $f_\mathrm{en} = \mathrm{Ha}$.
:::

**Ha below 0.3: the bulk.** The factor is 1.03 at most. The film is a passage, and the reaction takes place in the open water. All that you know from @sec:bub-narrow-gate holds.

**Ha above 3: the film.** Here $\tanh\mathrm{Ha}$ is 1 to half a percent. The gas never sees the bulk. The flux is $c_\mathrm{s}\sqrt{kD}$, and only the surface counts, not the volume.

**Between them** both happen. At Ha = 1 about a third reacts in the film, and two thirds arrive in the bulk. (@exr:bub-solve-the-film finds this share.)

::: example ex:bub-hatta (One film, three reactions)
*The question.* The film is that of @ex:bub-how-thin, with $k_\mathrm{m}$ = 1.0 × 10⁻⁴ m/s and $a$ = 200 m²/m³. Three reactions of first order have $k$ = 0.0050, 0.45 and 500 1/s. Where does each take place, and what does ten times the rate constant bring?

*The Hatta numbers.* From $\mathrm{Ha} = \sqrt{kD}/k_\mathrm{m}$: 0.032, 0.30 and 10.

*Is the bulk full or empty?* For small Ha compare $k$ with $k_\mathrm{m}a$ = 0.020 1/s, as in @eq:bub-in-a-row. The first reaction has $k$ four times smaller. So the bulk has $0.020/(0.020 + 0.0050)$ = 80 percent of what it could hold. The second has $k$ far above 0.020. Its bulk is nearly empty, with about 4 percent.

| $k$, 1/s | Ha | place | bulk | ten times $k$ brings |
| ---: | ---: | :--- | :--- | :--- |
| 0.0050 | 0.032 | whole liquid | 80 % full | about 3.6 times |
| 0.45 | 0.30 | whole liquid | nearly empty | 1.3 times |
| 500 | 10 | a tenth of the film | empty | 3.2 times |

*Look back.* None of the three gives ten times. For that $k$ must be far below $k_\mathrm{m}a$, so that the bulk is full. In the middle, nearly nothing happens for a long stretch of $k$, because the gas has to come first. And in the film it is the root of ten, for the same reason as in a pore: a faster reaction makes the working layer thinner (@prop:pel-large-modulus).
:::

Note the second row. It has a small Hatta number *and* an empty bulk. So there are two questions to ask and not one. The Hatta number says if the *film* catches the gas. The number $k/k_\mathrm{m}a$ says if the *bulk* uses it up. The films are so thin that these two are far apart.

::: example ex:bub-in-the-film (In the film)
*The question.* Take the fast reaction above, Ha = 10. How deep does the gas come? What is the flux of oxygen, and how much larger than without a reaction?

*The depth.* $\sqrt{D/k} = \sqrt{2.0\times10^{-9}/500}$ m = 2.0 × 10⁻⁶ m. That is 2 µm, the length of a bacterium. After three such ways only 5 percent is left.

*The flux.* With $c_\mathrm{s}$ = 0.26 mol/m³,
$$ J = c_\mathrm{s}\sqrt{kD} = \qty{0.26}{mol/m^3}\times\qty{1.0e-3}{m/s} = \qty{2.6e-4}{mol/(m^2.s)} . $$
Without the reaction, and with an empty bulk, it would be $k_\mathrm{m}c_\mathrm{s}$ = 2.6 × 10⁻⁵, a tenth.

*Look back.* The working layer of all bubbles together is $200\times2\times10^{-6}$ = 0.0004 of the mixture. In a tank with a thousand litres the reaction takes place in less than half a litre.
:::

## A pore and a film {#sec:bub-pore-and-film}

::: figure fig:bub-pore-and-film {fig=t6-12-pore-and-film width=1}
The same curve seen in a pore and in a film. Left, the pore of a pellet with $\phi$ = 3. Right, a film with Ha = 3. Near the mouth they are the same. They differ at the far end, where one is closed and the other open.
:::

The Thiele modulus and the Hatta number are the same formula, a length times $\sqrt{k/D}$ (@fig:bub-pore-and-film). But people like a small modulus and are glad of a large Hatta number. Why? In a pellet the catalyst is paid for, and a large $\phi$ means that much of it lies idle. In a film we count the *gas* that goes in, and the reaction helps to pull it. The mathematics is one. What you call good depends on what you pay for.

## When the partner runs out {#sec:bub-partner}

With Ha = 100, does the gas go in a hundred times as fast? Only if there are enough partners. R was said to be there in plenty. But a fast reaction uses it up in the film, and new R must come by diffusion, from the other side (@fig:bub-partner-runs-out).

::: figure fig:bub-partner-runs-out {fig=t6-12-partner-runs-out width=1}
Left: a reaction so fast that A and R cannot be at one place. They meet in a plane inside the film. Right: the enhancement factor for two amounts of partner. Each curve leaves the straight line and ends at its limit.
:::

In the limit of an infinitely fast reaction, A comes from the left and R from the right, and they meet at one plane. A and R react one to one. Then the plane stands where both fluxes are equal, and
$$ f_\mathrm{en} \le 1 + \frac{D_\mathrm{R}\,c_\mathrm{R}}{D\,c_\mathrm{s}} . $$ {#eq:bub-limit}
@exr:bub-partner-runs-out derives it. The sentence behind it is simple: *no reaction can be faster than its slower guest arrives.* Now $k$ has dropped out as well, and stirring counts again.

Oxygen dissolves so badly that a little partner is already much. With 1 mol/m³ of R, a thousandth of a mole in a litre, the limit is about 5. With a hundred times more it is near 400. (Both take the two diffusivities as equal.)

::: figure fig:bub-check-read-ha {fig=t6-12-check-read-ha width=1}
Four curves, P to S, of a gas in a film. The skin is on the left, the bulk on the right.
:::

::: check chk:reacting-on-the-way
1. Order the curves P to S of @fig:bub-check-read-ha by the Hatta number. Which film lets gas arrive in a bulk that is not empty?
2. A film has $k_\mathrm{m}$ = 2.0 × 10⁻⁴ m/s, and the gas has $D$ = 2.0 × 10⁻⁹ m²/s. From which $k$ on is Ha larger than 3?
3. A reaction runs at Ha = 8. Somebody stirs harder, so that $k_\mathrm{m}$ doubles and the bubbles stay as they are. What happens to the uptake?
:::
