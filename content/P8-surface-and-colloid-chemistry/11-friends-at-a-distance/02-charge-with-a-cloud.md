---
title: Charge with a Cloud
---

Rub a balloon and it holds a charge. A grain in water does not need to be rubbed. Nearly every solid that lies in water has a charge, and the question is only how it came by it.

## Three ways to a charge {#sec:dlv-three-ways}

::: figure fig:dlv-where-charge-comes-from {fig=p8-11-where-charge-comes-from width=1}
Three ways to a charge. Left: groups on the surface give an ion away or take one up. Middle: ions from the water sit down and stay. Right: a crystal was built with the wrong ion inside. Each sign stands for one charge, and the drawing is not to scale.
:::

*Ions that leave or come.* The surface of quartz is full of groups $\ce{Si-OH}$. In water of pH 7 some of them give away an $\ce{H+}$, and $\ce{Si-O-}$ stays behind. So quartz is negative in most waters, and it is less so in acid.

*Ions that sit down.* Many ions from the water stick to a surface and give it their charge. Section 5 has an ion that does it so well that it turns the sign around.

*Wrong ions inside.* In a sheet of clay an $\ce{Al^3+}$ often sits in a place that was made for a silicon with four charges. One plus is missing at each such place, once and for all, and no change of the pH can heal it. This is why the mud of a river is negative.

Most of the plastic balls of this chapter have a *plus* charge. They were made with amidine groups on their skin, and these take up an $\ce{H+}$ in acid water [@galli2020data]. The sign does not matter for what follows, as long as both grains have the same one.

## The cloud of a grain {#sec:dlv-cloud-of-a-grain}

A glass of muddy water does not give you a shock. For each minus charge on a grain a plus ion swims somewhere in the water. Where? Two forces of nature fight over it. The field of the grain pulls it near, and the heat drives it out into the water. The peace between them is a cloud, thick near the surface and thinner outside.

You know such a cloud from a single ion (@der:com-boltzmann-poisson). A grain is so large that its surface looks flat to the ions. Then the four steps give an even simpler curve.

::: figure fig:dlv-cloud-of-a-grain {fig=p8-11-cloud-of-a-grain width=1}
The skin of a minus grain in thin salt water and in strong salt water. Plus ions gather, and minus ions keep away. In strong salt the same charge is hidden within a much thinner layer. Simulated dice, with the number of ions from the law of the cloud.
:::

For a flat wall with the electric potential $\varphi_0$ at its surface, the potential at the distance $x$ is
$$ \varphi(x) = \varphi_0\,\mathrm{e}^{-x/\lambda_\mathrm{D}}, \qquad \lambda_\mathrm{D} = \frac{0.304\ \mathrm{nm}}{\sqrt{I/(\mathrm{mol/L})}} \ \text{at 25 °C} . $$ {#eq:dlv-fade}
Here $\lambda_\mathrm{D}$ is the Debye length (@def:com-debye-length) and $I$ the ionic strength. For table salt $I$ is the concentration. The exponential holds as long as $\varphi_0$ is small beside $k_\mathrm{B}T/e = 25.7$ mV, and it is still fair at twice this value. After one Debye length 37 percent are left, and after three lengths 5 percent.

::: figure fig:dlv-potential-falls-off {fig=p8-11-potential-falls-off width=1 interactive=dlv-potential-falls-off}
The potential in front of a surface with 30 mV, in four salt waters. The more salt, the shorter the reach. Computed. On the web page you can choose the salt.
:::

::: example ex:dlv-reach (How far is a grain felt?)
How long is the Debye length in table salt with 1, 100 and 700 mmol/L?

$0.304/\sqrt{0.001} = 9.6$ nm, $0.304/\sqrt{0.100} = 0.96$ nm and $0.304/\sqrt{0.700} = 0.36$ nm.

The first is about the salt of a soft river. The last is about the salt of the sea. On the way to the sea the reach of the charge shrinks from the size of a protein to the size of a water molecule or two.

*And the pull?* It does not notice the salt. At the gap $h$ it is $A_\mathrm{H}r/(12h)$ in the river and in the sea.
:::

Read the last two sentences again. The whole chapter hangs on them. One force has a reach that the salt sets, and the other one has not.

How many charges does such a grain have? The slope of the potential at the surface gives the charge on each square metre, $\sigma = \varepsilon_\mathrm{r}\varepsilon_0\varphi_0/\lambda_\mathrm{D}$. For 30 mV in 10 mmol/L this is $6.9\times10^{-3}\ \mathrm{C/m^2}$, or one elementary charge on each 23 nm². The model grain has about 5400 of them.

## A potential that one can measure {#sec:dlv-zeta}

Nobody can put a wire on a grain of 200 nm. But one can let it walk. In an electric field a minus grain goes to the plus side, and the plus ions of its cloud go the other way and drag the water with them. A microscope or the flicker of light (@sec:stl-memory) gives the speed.

::: figure fig:dlv-zeta-where {fig=p8-11-zeta-where width=1}
Where the zeta potential sits. A thin layer of water and ions goes along with the grain. At its outer edge the water begins to slip, and the potential at this edge is called zeta.
:::

::: definition def:dlv-zeta-potential (Zeta potential) {lean="none: a definition"}
The **zeta potential** $\zeta$ of a grain is the electric potential at the place where the liquid begins to slip along the moving grain, measured against the liquid far away.
:::

If the cloud is thin beside the grain, the speed $u$ in the field $E$ obeys
$$ u = \frac{\varepsilon_\mathrm{r}\varepsilon_0\,\zeta}{\eta}\,E . $$ {#eq:dlv-walk}
The ratio $\mu = u/E$ is the *mobility*. The size of the grain does not stand in the formula. The field pulls on a larger grain with more charge, but the drag of the water grows by the same factor.

::: figure fig:dlv-walk {fig=p8-11-grains-walk-in-a-field width=1}
How zeta is measured. The grains walk to one side, the ions of the cloud go to the other one. The arrows are not to scale.
:::

::: example ex:dlv-zeta (From a walk to a potential)
Plastic balls with plus charges walk with the mobility $2.68\times10^{-8}\ \mathrm{m^2/(V\,s)}$ in table salt with 100 mmol/L [@galli2020data]. How large is $\zeta$? Take $\varepsilon_\mathrm{r} = 78.4$ and $\eta = \qty{0.890}{mPa.s}$.

$$ \zeta = \frac{\eta\mu}{\varepsilon_\mathrm{r}\varepsilon_0} = \frac{8.90\times10^{-4}\times2.68\times10^{-8}}{78.4\times8.85\times10^{-12}}\ \mathrm{V} = 0.034\ \mathrm{V} . $$

So 34 mV. A mobility of $1.0\times10^{-8}\ \mathrm{m^2/(V\,s)}$ is always 12.8 mV in water of 25 °C.
:::

The same balls give 47 mV in 8 mmol/L, 34 mV in 100 mmol/L and 14 mV in 1 mol/L. *Did they lose their charge?* No. The groups are still on the skin. The salt has drawn the cloud in, and more of it now sits inside the edge where the water slips. Zeta says what the neighbours can see of the charge. It is not the charge, and it is not the potential of the bare surface.

A data sheet may tell you: "zeta is 30 mV or more, so the liquid is stable." Can that be right? Zeta says nothing of the pull, nothing of the size, and little of the reach. Keep the sentence in mind until @sec:dlv-thirty-millivolts.

::: check chk:dlv-cloud (Check yourself)
1. Which stuff is likely to change the sign of its charge with the pH: quartz or a sheet of clay with wrong ions inside?
2. The salt goes from 10 to 40 mmol/L. What happens to the Debye length?
3. Two grains have the same zeta potential, and one is three times as large. Which one walks faster in the field?
4. A grain walks to the minus side. Which sign has its charge?
:::
