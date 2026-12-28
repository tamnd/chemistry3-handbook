---
title: Add the Two
---

Now you have a pull and a push, each with its own curve. A grain does not feel them one after the other. It feels the sum. And the sum has a shape that none of its parts has.

## What two clouds do to each other {#sec:dlv-two-clouds}

Two minus grains push each other off. It sounds like the law of Coulomb, but it is not that simple. Each grain with its cloud is neutral as a whole. From far away there is nothing to feel. The push begins when the clouds touch.

::: figure fig:dlv-two-clouds-overlap {fig=p8-11-two-clouds-overlap width=1}
Two grains with their clouds. Where the clouds overlap, there are more ions than outside. The heat of the ions presses like a gas, and the water streams in between. This drives the grains apart. Simulated dice.
:::

In the middle between the grains stand the ions of *both* clouds. There are more of them than in the water outside, and they press against the walls as a gas presses against a vessel. This extra pressure is the push. It is the pressure of osmosis, in a gap of a few nanometres.

::: theorem thm:dlv-two-clouds (The push of two clouds) {lean="none: a chain of physical assumptions"}
Two equal balls with the radius $r$, the gap $h$ and a small surface potential $\varphi_0$ have the energy of repulsion
$$ V_\mathrm{push}(h) = 2\pi\,\varepsilon_\mathrm{r}\varepsilon_0\,r\,\varphi_0^2\;\mathrm{e}^{-h/\lambda_\mathrm{D}} . $$ {#eq:dlv-push}
It holds for $h \ll r$, for clouds that overlap only weakly, and for a salt with single charges.
:::

*Why?* In the middle of the gap the two tails add up, so the potential there is $\varphi_\mathrm{m} = 2\varphi_0\mathrm{e}^{-h/2\lambda_\mathrm{D}}$. The rule of chances gives the plus ions a factor $\mathrm{e}^{y}$ and the minus ions $\mathrm{e}^{-y}$, with $y = e\varphi_\mathrm{m}/k_\mathrm{B}T$. For a small $y$ the sum $\mathrm{e}^y + \mathrm{e}^{-y}$ is $2 + y^2$. So the first change drops out, because one kind of ion gains what the other one loses, and the second one stays. With $n$ ions of each kind in a cubic metre of the water outside, the extra pressure is $\Pi = nk_\mathrm{B}T\,y^2$. Put in the middle potential, and use $\lambda_\mathrm{D}^2 = \varepsilon_\mathrm{r}\varepsilon_0k_\mathrm{B}T/(2ne^2)$:
$$ \Pi = \frac{2\,\varepsilon_\mathrm{r}\varepsilon_0\,\varphi_0^2}{\lambda_\mathrm{D}^2}\;\mathrm{e}^{-h/\lambda_\mathrm{D}} . $$ {#eq:dlv-pressure}
To get the energy per square metre, add up this pressure from far away to the gap. That gives one factor $\lambda_\mathrm{D}$. To go from walls to balls, use the rings of @eq:dlv-rings. That gives $\pi r$ and one more $\lambda_\mathrm{D}$. Both lengths under the line are eaten up, and @eq:dlv-push is what remains.

*And when the potential is not small?* Close to a strongly charged wall the cloud is so dense that it hides a part of the charge by itself. From outside such a wall looks like one with the smaller potential
$$ \varphi_* = \frac{4k_\mathrm{B}T}{e}\,\tanh\frac{e\varphi_0}{4k_\mathrm{B}T} . $$ {#eq:dlv-seen}
We take this from the theory of the full cloud. Put $\varphi_*$ in place of $\varphi_0$ in @eq:dlv-push. For 30 mV it is 29.2 mV, so there is hardly a change. But it can never be more than 103 mV, however strong the charge is. This ceiling comes back in Section 5.

## The sum by hand {#sec:dlv-sum-by-hand}

Do not trust a formula that you have not added up once. Take our model grain: $r = 100$ nm, $A_\mathrm{H} = 10^{-20}$ J, 30 mV, in table salt with 10 mmol/L. Then the push is $90\,k_\mathrm{B}T$ at $h = 0$ and falls to 37 percent with each 3.04 nm. The pull is $20\,k_\mathrm{B}T$ at 1 nm and goes with one over the gap.

| Gap in nm | 0.3 | 0.5 | 0.7 | 1 | 2 | 3 | 5 | 10 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Push in $k_\mathrm{B}T$ | 81.7 | 76.5 | 71.6 | 64.9 | 46.7 | 33.6 | 17.4 | 3.4 | 0.1 |
| Pull in $k_\mathrm{B}T$ | −67.5 | −40.5 | −28.9 | −20.2 | −10.1 | −6.7 | −4.0 | −2.0 | −1.0 |
| Sum in $k_\mathrm{B}T$ | 14.2 | 36.0 | 42.7 | 44.7 | 36.6 | 26.9 | 13.4 | 1.3 | −0.9 |

::: figure fig:dlv-two-tables {fig=p8-11-two-tables-one-sum width=1}
The table as a graph. Each stick of the push goes up, each stick of the pull goes down, and the points are the sums. Join the points and you have the curve of this chapter.
:::

What happened? Far out both are small, and the pull wins by a little, because one over $h$ outlives every exponential. In the middle the push wins. Close to the touch the pull wins again, because one over $h$ grows without end and the push does not. So there is a *hill*, and behind the hill a deep *hole*.

::: theorem thm:dlv-sum (The energy of two grains) {lean="none: the sum of two models"}
For two equal grains with the radius $r$ and the gap $h \ll r$
$$ V(h) = 2\pi\,\varepsilon_\mathrm{r}\varepsilon_0\,r\,\varphi_*^2\,\mathrm{e}^{-h/\lambda_\mathrm{D}} - \frac{A_\mathrm{H}\,r}{12\,h} . $$ {#eq:dlv-sum}
This sum is the **DLVO theory**, after Derjaguin, Landau, Verwey and Overbeek. Both parts go with $r$, so a grain with twice the radius has a hill of twice the height at the same gap.
:::

::: figure fig:dlv-hill-and-hole {fig=p8-11-hill-and-hole width=1}
The energy of two model grains in table salt with 100 mmol/L, with the names of its parts. The first hole goes down far below the picture, until the surfaces touch. Computed.
:::

::: figure fig:dlv-history {fig=p8-11-history-1941-1948 width=1}
Four names, two countries and a war. The years are from [@overbeek1980] and [@utrechtoverbeek].
:::

Four people found this sum, two and two, without knowing of each other. Boris Derjaguin and Lev Landau printed it in Moscow in 1941. Evert Verwey and Theo Overbeek worked on it at the Philips company in the Netherlands in the years of the war, beside their work on screens that glow. They could hardly publish it, and it came out in papers in 1946 and as a book in 1948 [@utrechtoverbeek]. The four letters keep the peace between the two pairs.

::: figure fig:dlv-three-parts {fig=p8-11-three-parts-of-dlvo width=1 interactive=dlv-three-parts-of-dlvo}
Pull, push and sum for the model grain in 50 mmol/L. The push is above the line, the pull is below it. Computed. On the web page you can change the salt and the potential, and look when the hill goes away.
:::

## What the shape means {#sec:dlv-what-the-shape-means}

*The hill is a door that is locked.* Two grains that dance towards each other have about one $k_\mathrm{B}T$ to spend. The chance to have $V$ is $\mathrm{e}^{-V/k_\mathrm{B}T}$ (@eq:bol-ratio). With a hill of $45\,k_\mathrm{B}T$ it is one in $3\times10^{19}$. The mud stays mud.

*The hole is a trap.* Who gets over the hill falls in and does not come out. So the brown water is not at peace. It waits. Clumping would lower its energy, and only the hill holds it back, as a wall of rock holds back a lake in the mountains. A chemist knows the same picture from a mixture that is slow to react.

*The second hole is a loose hold.* Look at the right side of @fig:dlv-hill-and-hole, at 4.3 nm. There the curve dips to $-3.7\,k_\mathrm{B}T$. For our grain this is a short stop. But the depth goes with $r$. For grains with a radius of 500 nm it is $-18\,k_\mathrm{B}T$, and they hold together with a film of water between them. Such flakes fall apart when you shake the glass, and they come back when you let it stand.

::: figure fig:dlv-second-hole {fig=p8-11-second-hole width=1}
The outer part of the curve in 100 mmol/L, for three sizes of grain. Large grains rest in the second hole without ever crossing the hill. Computed.
:::

::: check chk:dlv-sum (Check yourself)
@fig:dlv-check-stable shows the energy of four pairs of grains, A, B, C and D.

1. Which liquid clumps at once? Which one lasts longest?
2. In which one do you expect flakes that a shake breaks up?
3. The curve of C belongs to grains of one stuff. Sketch the curve for grains with twice the radius in the same water.
4. Why can no salt in the world take away the first hole?
:::

::: figure fig:dlv-check-stable {fig=p8-11-check-find-the-stable width=1}
Four curves of energy against the gap for the check question. The scale is the same for all.
:::
