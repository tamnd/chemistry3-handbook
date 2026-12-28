---
title: An Acid for Nanoseconds
---

Begin with a smaller molecule. 2-Naphthol is two rings of carbon that share a side, with one OH group on them. In water the OH group can give its proton away, as every acid does:

$$ \ce{ArOH + H2O <=> ArO- + H3O+} . $$

Ar stands for the two rings. The acid constant belongs to a weak acid, p$K_\mathrm{a}$ = 9.5 [@hurley2021]. In water of pH 6 only 3 of 10,000 molecules have lost the proton.

## One molecule, two glows {#sec:nap-two-glows}

Both forms take ultraviolet light, and both glow. But they do it at different wavelengths. This is what makes 2-naphthol so useful: *the colour of the glow tells which form was there when the light came out.*

| 2-Naphthol | takes most light at | glows most at |
| --- | --- | --- |
| the acid, ArOH | 329 nm | 360 nm |
| its base, ArO⁻ | 350 nm | 425 nm |

The four numbers are from a review [@hurley2021]. The glow of the acid lies in the near ultraviolet, which nobody can see. The glow of the base is violet.

*Ultraviolet lamps and lasers harm eyes and skin before one notices it. In this chapter they belong to other people, in rooms with shields and with training, and you work with their numbers.*

::: figure fig:nap-three-views {fig=p9-08-three-views-photoacid width=1}
2-Naphthol in three views: a glass with the solution, one molecule that has taken a photon and stands beside water, and the two maps of its acid and its base. The base has the shorter arrows.
:::

Now picture the experiment that made people wonder. A solution stands at pH 6. A lamp sends light of 329 nm into it. This light goes to the acid, for there is hardly anything else. If an excited molecule were the old molecule with more energy, then only the acid could shine, at 360 nm. But the glow at 425 nm appears too. Some molecules took the light as acids and gave it back as bases.

The proton left *while the molecule was excited*. Nearly a hundred years ago Weber was the first to see that a molecule becomes another acid in light, and Theodor Förster explained it later [@yucknovsky2025]. You will walk Förster's way in the next section.

::: definition def:nap-photoacid (Photoacid) {lean="none: a definition, with nothing to prove"}
A **photoacid** is an acid that becomes much stronger when it takes a photon. The acid constant of its excited form gets a star: $K_\mathrm{a}^*$, and p$K_\mathrm{a}^*$ < p$K_\mathrm{a}$.
:::

The word has a second use. In the making of chips, a photoacid is often a substance that *breaks* in light and leaves an acid behind for good. This book means the first kind, which comes back.

For 2-naphthol the excited molecule has p$K_\mathrm{a}^*$ = 2.8 [@hurley2021]. Another review writes 3.3 [@sulzner2025]. You will soon see why such numbers do not agree to the last digit.

::: example ex:nap-naphthol (How much stronger?)
*The question.* 2-Naphthol goes from p$K_\mathrm{a}$ = 9.5 to 2.8. By which factor does the acid become stronger? How much energy is this? And which share *would* have lost its proton at pH 6 if the excited molecules had all the time they wanted?

*Guess first.* The difference is 6.7 units, and each unit is a factor of ten. So the factor lies between a million and ten million.

*Work.* The factor is $10^{9.5 - 2.8} = 10^{6.7} = 5.0 \times 10^{6}$. One unit of p$K_\mathrm{a}$ is worth $RT\ln 10$ = 5.708 kJ/mol at 25 °C, so the change is $6.7 \times 5.708$ = 38 kJ/mol. For the shares take @eq:buf-ratio. In the dark
$$ \frac{[\ce{ArO-}]}{[\ce{ArOH}]} = 10^{6 - \qty{9.5}{}} = \qty{3.2}{} \times 10^{-4}, $$
which is 0.03 %. In light it is $10^{6 - 2.8} = 1600$, which is 99.9 %.

*Look back.* An acid with 2.8 is as strong as the sour acids of a kitchen, or a little stronger. And 38 kJ/mol is a small part of what the photon brought: at 329 nm it was 364 kJ for a mole.
:::

Look at the last line again. The photon brings 364, and the acid becomes stronger by 38. Where is the rest? It is still in the molecule, until it comes out as light or goes into the water as heat. The proton leaves an *excited acid* and what stays behind is an *excited base*. Both are up.

## What the photon moved {#sec:nap-what-moved}

Why does the proton leave? Look at the oxygen atom. In the dark a pair of its electrons leans a little into the rings, as in phenol (@sec:whe-phenol). When a photon lifts an electron, the cloud takes another shape. In this shape there is less of the cloud on the oxygen, and more of it out on the rings. The computations for 2-naphthol show it: the electron density moves away from the OH group [@hurley2021].

::: figure fig:nap-charge {fig=p9-08-where-the-charge-goes width=1}
Where the cloud of 2-naphthol is thicker and where it is thinner after the photon. A drawing, not a computation. The oxygen has lost a part of its share, and its hold on the proton is weaker.
:::

An oxygen with less of the cloud holds a proton less well. And if the proton leaves, the charge that stays behind can spread over the rings, where the excited molecule has room for it. Both help. You know the second reason from the dark: a base is weak when its charge has room.

So the strength of an acid is not written in its formula. It is written in its cloud, and light changes the cloud.

## Not hotter but other {#sec:nap-not-hotter}

There is a way to think about light that sounds right and leads astray. *Light is energy. Heat is energy. So an excited molecule is a molecule that is hot.* Let us test it with numbers.

Suppose the photon had only made the molecule hot. The dark molecule holds its proton firmly: at 25 °C the step costs $9.5 \times 5.708$ = 54 kJ/mol. A hot molecule would shake its OH bond more. It would throw the proton off a little more often, and take it back a little more often too. It would remain a weak acid in a hurry. And within some ten picoseconds the neighbours in the liquid would have taken the heat away (@sec:jab-stairs), long before the light comes out.

This is not what people see. The excited molecule sits on the lowest rung of S₁, as cold as the water around it, and it is a *strong* acid.

::: figure fig:nap-not-hotter {fig=p9-08-not-hotter-but-other width=1}
A hot molecule on the left and an excited one on the right. The hot one has the old cloud and shakes. The excited one is calm and has a new cloud.
:::

*Heat changes how often. Light changes what.* Heat gives the same molecule more pushes, and it reaches the same places sooner. Light puts another molecule in its place, for a while, with other partners. In greater and greater heat 2-naphthol would fall to pieces before it became a strong acid.

::: misconception mis:nap-hot (An excited molecule is a hot molecule)
*Why people think so.* Both have more energy than the molecule before, and at the end the energy of most photons does become heat.

*What is wrong* (@sec:nap-not-hotter). The energy of heat sits in the motion of the atoms. The energy of an excited molecule sits in its cloud, and the atoms can be calm. The two have different acid constants, different potentials and different partners.

*A test.* Ask for something that heat cannot do. Heat moves a p$K_\mathrm{a}$ by a small step for each ten degrees. A photon moves it by seven units, in a liquid that stays at 25 °C.
:::

::: figure fig:nap-error-hot {fig=p9-08-error-a-hot-molecule width=1}
Two sentences about the same molecule, and what each of them would let you expect.
:::

## Slide the pH {#sec:nap-slide}

Which glow would you see at which pH? Think of the two constants as two marks on the scale of pH. Above 9.5 the base is there already before the light comes, so the base shines. Below 2.8 even the excited acid keeps its proton, so the acid shines. Between the two marks the light finds an acid and may leave a base.

::: figure fig:nap-two-glows {fig=p9-08-two-glows-of-naphthol width=1 interactive=two-glows-of-naphthol}
What takes the light and what gives it, against the pH: a model for 2-naphthol, not a measurement. Between the two marks the answer depends on how often the proton leaves within one lifetime. On the web page you change this number and the pH.
:::

The curve has a flat piece in the middle, and its height is not given by the acid constants. It says how many of the excited molecules lose the proton *in time*. Keep this in mind until the third section.

::: check chk:nap-which-form-shone
@fig:nap-check-form shows the glow of an invented photoacid in three glasses. The acid glows at 400 nm and the base at 500 nm. In the dark p$K_\mathrm{a}$ is 8. All three glasses got light that only the acid takes.

1. In which glass did all excited molecules keep the proton?
2. In which glass did most of them lose it, and how do you see that it happened after the photon?
3. In glass C both bands are there. Name two different reasons that could make the race end so evenly.
:::

::: figure fig:nap-check-form {fig=p9-08-check-which-form-shone width=1}
For @chk:nap-which-form-shone. The curves are invented.
:::
