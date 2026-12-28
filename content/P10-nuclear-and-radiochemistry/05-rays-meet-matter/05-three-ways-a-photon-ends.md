---
title: Three Ways a Photon Ends
---

"It ends", we have said until now, as if a photon simply went out. It never does. Its energy must go somewhere, and so must its push. There are three ways, and in each of them an electron comes out fast (@fig:rys-three-endings).

::: figure fig:rys-three-endings {fig=p10-05-three-endings width=1}
Three ways in which a photon meets matter. Left, one electron takes all. In the middle, one electron takes a part, and a weaker photon flies on. Right, near a nucleus, a photon of high energy becomes an electron and a positron. Our drawing.
:::

## One electron takes all {#sec:rys-one-takes-all}

::: definition def:rys-photoelectric-effect (Photoelectric effect) {lean="none: a definition"}
In the **photoelectric effect** one electron of an atom takes the whole energy of a photon and leaves the atom. The photon is gone. The electron has the energy of the photon less the price of its place.
:::

You have seen it with violet light on a metal (@sec:lin-weak-lamp-wins). There the light was hardly strong enough for the loosest electrons. A gamma photon could take any of them, and it takes the *deepest*, where the price is highest. Why? A free electron cannot swallow a photon, because then the energy and the push would not both come out right. Something heavy has to take a part of the push, and only an electron that is bound tightly has a nucleus to pass it on to.

Two things follow. *First, an atom with many protons is much better at it,* for it binds its inner electrons tightly. *Second, a photon with much energy finds the electrons too loose.* From 100 to 200 keV the photoelectric part of lead falls to a sixth, and from there to 662 keV to a twentieth.

The atom has a hole near its nucleus now. Another electron falls into it, and an X-ray with the colour of the element leaves (@sec:nuc-two-lines-for-each-metal).

## One electron takes a part {#sec:rys-one-takes-a-part}

::: definition def:rys-compton-scattering (Compton scattering) {lean="none: a definition"}
In **Compton scattering** a photon meets an electron that is nearly free, gives it a part of its energy, and flies on in a new direction with the rest.
:::

It goes as with two balls. Arthur Compton said in his Nobel lecture of 1927 that he had treated the photon as a particle that hits an electron, with the sum of the energies and the sum of the pushes kept. The pushed electrons were unknown then, and within a few months they were found [@compton1927]. A photon that only grazes the electron loses next to nothing. A photon that is thrown straight back loses the most.

::: law law:rys-compton-edge (The most that one electron can take) {lean="none: a result of the conservation of energy and momentum in special relativity"}
From a photon of the energy $E$ a free electron can take at most
$$ E_\text{edge} = E\cdot\frac{2E/mc^2}{1+2E/mc^2} , \qquad mc^2 = 511\ \mathrm{keV} . $$ {#eq:rys-compton-edge}
:::

::: derivation der:rys-compton-edge (Straight back) {lean="none: conservation of energy and momentum, on paper"}
The photon has the energy $E$ before and $E'$ after, and it is thrown straight back. A photon of the energy $E$ carries the momentum $E/c$. So the electron gets the energy $T = E - E'$ and the momentum $p$ with $pc = E + E'$. For an electron $(T+mc^2)^2 = (pc)^2 + (mc^2)^2$, which is $T^2 + 2T\,mc^2 = (pc)^2$. Put both in: $(E-E')^2 + 2(E-E')\,mc^2 = (E+E')^2$. The squares cancel except for $4EE'$, and $E' = E/(1+2E/mc^2)$ is left. Then $T = E - E'$ is the formula.
:::

::: example ex:rys-edge (Where the slope ends)
*Question.* What is the most that one electron can take from a photon of caesium-137, 661.7 keV?

*Work.* $2E/mc^2 = 2\times661.7/511.0 = 2.590$, and so $E_\text{edge} = 661.7\times2.590/3.590 = 477$ keV.

*Check.* The photon that flies back has $661.7 - 477.4 = 184.3$ keV. Its momentum is 184.3 keV$/c$ to the left, and the electron must have $661.7 + 184.3 = 846.0$ keV$/c$ to the right. An electron of 477.4 keV has $\sqrt{477.4^2 + 2\times477.4\times511.0} = 846.0$. The pushes agree.

*What it means.* An electron can get 0 to 477 keV in one hit, or all 662 if it takes the photon whole. *Between 477 and 662 there is nothing for one hit.* In the spectrum below you will see this gap.
:::

This ending asks for no nucleus. It needs electrons, and it does not matter whose they are. So here a gram of lead can do no more than a gram of water. It does even a little less, since it has fewer electrons for each gram.

## Two out of one {#sec:rys-pair}

The third way needs a rich photon. Close to a nucleus it can vanish and leave an electron and a positron. The two cost $2\times511 = 1022$ keV, so a photon with less can never do it, and one with a little more seldom does. For the photon of potassium-40, 1461 keV, it makes up a seven-hundredth of all events in water. In lead it overtakes the photoelectric effect at 2000 keV and leads from about 5000 on. The positron ends as in @sec:rys-positron: some millimetres on, two photons of 511 keV fly apart.

## Who rules where {#sec:rys-who-rules}

::: figure fig:rys-who-rules {fig=p10-05-who-rules-where width=1 interactive=rys-who-rules-where}
The attenuation coefficient for each gram of lead and of water, against the energy of the photon, both in steps of ten. The thin lines are the shares of the three endings. A photon that only changes its direction and keeps its energy is counted in the thick line and has no thin one. Curves through single values of the database [@nistxcom2026].
:::

In water one ending rules nearly the whole picture. From 30 keV to more than 10,000 it is the partial hit. A body is mostly water, so in hospital pictures the photons are mostly *scattered* and not taken.

In lead all three have their kingdom. The left side belongs to the photoelectric effect, up to a little more than 500 keV. The step at 88 keV is the price of the two deepest electrons: a photon with 87 keV cannot pay for them, and one with 89 can. There the coefficient jumps from 1.9 to 7.7 cm²/g [@hubbell2004].

So Table E is explained. *Lead has two sorts of strength.* It is heavy, so a centimetre of it holds eleven times as many grams as a centimetre of water. This helps at each energy. And it has 82 protons, which helps only as long as one electron takes all (@fig:rys-why-lead).

::: figure fig:rys-why-lead {fig=p10-05-why-lead width=1}
The attenuation coefficient for each gram against the number of protons, for nine elements at two energies [@hubbell2004]. At 100 keV lead does 37 times as much as carbon, and at 600 keV half as much again.
:::

## Peak and slope {#sec:rys-peak-and-slope}

Now you can read the picture of @sec:sur-three-features from the inside. A counter that measures energies does not see the photon. It sees what the *electron* leaves in the crystal, and it writes a stroke at this energy (@fig:rys-peak).

::: figure fig:rys-peak {fig=p10-05-peak-and-edge-explained width=1}
The strokes of a crystal for photons of 662 keV, a model computed from the law of the partial hit and smeared as a real counter smears. Three endings make three parts.
:::

- *The peak at 662 keV.* One electron took all, or the photon was hit several times and still ended in the crystal. All the energy stayed.
- *The slope from 0 to 477 keV.* One partial hit, and then the weaker photon left the crystal. The stroke stands at what the electron got.
- *The gap between them.* No single hit can give so much. What is there comes from two or three hits.

A larger crystal has a higher peak and a lower slope, because fewer photons get out. A nucleus always sends the same photon. *The slope is made by the counter, and only the peak is the name of the nucleus.*

:::: check chk:rys-which-ending
::: figure fig:rys-check-ending {fig=p10-05-check-which-ending width=1}
Four photons in two materials. The last column is empty.
:::

1. Fill the last column of @fig:rys-check-ending with the ending that is the most frequent. Use @fig:rys-who-rules.
2. A photon of 900 keV ends in lead. Can a positron come out?
3. Bones hold much calcium, with 20 protons. At 60 keV they stand out in a picture, and at 600 keV they hardly do. Why?
4. Compute the edge for the 1461 keV photon of potassium-40.
::::
