---
title: A Band That Reads the Metal
---

A distance that changes by 2 pm is hard to measure. You need a good crystal, and a week. The same change moves the band of carbon monoxide by a hundred units, and to see this you need a minute. So the band is what chemists look at. It is the first thing that they measure on a new carbonyl, and now you learn to read it.

## From a band to a spring {#sec:cbo-spring}

::: figure fig:cbo-spring {fig=i3-03-spring-between-two-atoms width=1}
Carbon and oxygen as two balls with a spring between them. The metal pulls at no spring. It changes the stiffness.
:::

For two balls on a spring the stiffness follows from the band (@sec:shk-stiffness):

$$k = 4\pi^2 c^2 \mu\, \tilde\nu^2, \qquad \mu = \frac{m_\mathrm{C}\, m_\mathrm{O}}{m_\mathrm{C} + m_\mathrm{O}}$$ {#eq:cbo-stiffness}

Here $\tilde\nu$ is the number of the band, $c$ the speed of light, and $\mu$ the mass that two balls have together when they swing against each other. For carbon and oxygen $\mu$ is 6.857 u. With $\tilde\nu$ in cm⁻¹ all the constants become one number, and $k = (\tilde\nu/49.75)^2$ in N/m.

::: example ex:cbo-from-band-to-stiffness (A softer spring in chromium hexacarbonyl)
The band of the free molecule is 2143 cm⁻¹, and that of $\ce{Cr(CO)6}$ is 2000 cm⁻¹. How much softer is the spring?

*Work it out.* For the free molecule $k = (2143/49.75)^2 = 1855$ N/m. For the complex $k = (2000/49.75)^2 = 1616$ N/m. The share is $1616/1855 = 0.871$.

*A shorter way.* The masses are the same, so they drop out of the share: $(2000/2143)^2 = 0.871$.

*Look back.* The band went down by 7 percent and the spring by 13. It is about twice as much, because of the square. And 13 percent is a lot. In I2 the bond got longer by 1.2 pm of 113 (@ex:mlo-carbon-monoxide-grows). That is one percent, and nobody would have believed it from the distance only.
:::

This $k$ is a number for comparing. It treats one carbon atom and one oxygen atom as if they swung by themselves. In a complex they do not: the carbon atom pulls a little at the metal, and six carbon monoxide round one metal feel each other (@sec:cbo-six). So do not use it as a measured constant of the bond. Use it to ask "stiffer or softer, and by how much".

::: figure fig:cbo-ruler {fig=i3-03-ruler-of-stiffness width=1}
The stiffness of the spring as a share of the free molecule, for octahedra, tetrahedra, and carbon monoxide on two and on three metals. Computed from single bands with @eq:cbo-stiffness [@eliasmetalcarbonyls; @berg2025; @schmitt2021].
:::

## Five charges, one line {#sec:cbo-line}

Now go back to the five complexes of the first page. Each has six carbon monoxide and 18 electrons. The only thing that changes is the charge in the middle: from titanium with 22 protons to iron with 26.

::: figure fig:cbo-line {fig=i3-03-line-of-the-charge width=1}
The band of five octahedra against the charge of the whole complex. The line goes as near to all five points as it can. Below, how far each point is off the line.
:::

::: law law:cbo-charge-line (The line of the charge) {evidence=lab:cbo-line-of-charges lean="none: a line through five measured bands"}
For the metals of the first row with six carbon monoxide, the band in the infrared rises by about 115 cm⁻¹ with each positive charge:

$$\tilde\nu \approx 1982\ \mathrm{cm^{-1}} + 115\ \mathrm{cm^{-1}} \cdot q$$

*Where it stops.* It is a line through five points, from $q = -2$ to $q = 2$, and the points lie up to 18 cm⁻¹ from it. It holds for six carbon monoxide and nothing else on the metal. For other shapes and other neighbours the numbers are different.
:::

Why a rise? The more positive the metal, the more strongly it holds its d electrons. Their level goes down, away from the empty clouds of carbon monoxide. The taking gets weaker, less goes into the cloud with the star, and the spring gets stiffer. For titanium with 2− it is the other way round: the metal has more electrons than it can hold well, and the six neighbours take them. The spring has two thirds of the stiffness that it had, 0.67.

::: figure fig:cbo-slide {fig=i3-03-slide-the-charge width=1 interactive=slide-the-charge}
Three things on one slider: the electrons in the empty cloud, the two bonds, and the band. In the moving form you set the charge from 2− to 2+. The bands are the measured ones. The lengths and the clouds are drawn to show the direction.
:::

::: example ex:cbo-place-on-the-line (Is iron on the line?)
For $\ce{[Fe(CO)6]^2+}$ the line gives $1982 + 2 \times 115 = 2212$ cm⁻¹. Measured are 2204 [@berg2025]. What does that say?

*Work it out.* The point is 8 cm⁻¹ below the line. The other points are off by up to 18. So iron is on the line, as well as this line can tell.

*Look at the size.* The free molecule has 2143. Here the band is *higher* than that. No taking at all would bring us back to 2143 and not beyond. So there must be something else that makes the spring stiffer.

*Look back.* People have computed where it comes from. The positive charge in the middle pulls at the electrons and at the nuclei of carbon monoxide, and in the balance this makes the bond between carbon and oxygen a little shorter. This pull is there in all five. The taking works against it. In the titanium ion the taking wins by far, and in the iron ion the pull does [@vanderlubbe2020].
:::

So the zero of our ruler is not where we thought. A band at 2143 does not mean "no taking". It means that two effects are equal. That is a good thing to know about each ruler: where is its zero, and who has put it there?

The line knows something else. $\ce{V(CO)6}$ has 17 electrons and no charge. Its band is 1976 [@eliasmetalcarbonyls], 6 below the line. Chromium with 17 electrons and the charge 1+ has 2094 [@bohnenberger2019], 3 below. We did not use these two for the line. They are on it all the same. So the band asks for the charge, and it does not care much if the total is 17 or 18.

::: figure fig:cbo-check-place {fig=i3-03-check-place-a-complex width=1}
For @chk:cbo-place. The line of @fig:cbo-line without its points, and three bands without a name.
:::

::: check chk:cbo-place
Each of the three bands in @fig:cbo-check-place belongs to a metal of the first row with six carbon monoxide.

1. Read the charge of each complex from the line.
2. For each charge, which metal gives 18 electrons?
3. The band A is not manganese. Which other metal can it be, and how many electrons does it count then?
4. The band C stands at 1747. How far is it from the line? Would you be worried?
:::

## Another shape, another line {#sec:cbo-tetrahedra}

::: figure fig:cbo-tetrahedra {fig=i3-03-tetrahedra-have-their-own-line width=1}
Three tetrahedra with 18 electrons beside the octahedra. The first step is 167, and the second is 75 [@schmitt2021; @eliasmetalcarbonyls].
:::

Three complexes have four carbon monoxide: $\ce{Ni(CO)4}$ with 2057, $\ce{[Co(CO)4]^-}$ with 1890 and $\ce{[Fe(CO)4]^2-}$ with 1815. They fall with the charge as well. But the first step is more than twice as large as the second. You can lay a ruler through three points like these, and you will be off by 30. So this is no straight line. We do not know the reason, and with three points nobody should pretend to know one.

Look at the ion with iron. In Chapter 2 the ionic count gave this iron ten d electrons and the oxidation number −2, and we asked how far these electrons are shared. Here is an answer in numbers. From nickel to iron the band has gone down by 242 cm⁻¹, and the spring is down from 0.92 to 0.72 of the free molecule. The two extra electrons have not stayed on the metal. A good part of them sits in the four neighbours, in the clouds with a star.

## Is it carbon and oxygen at all? {#sec:cbo-heavy}

A spectrum has many bands. How do you know that the one at 2000 belongs to carbon and oxygen, and not to something else in the flask? There is a clean test. Change the mass of one atom and leave everything else as it is.

::: figure fig:cbo-heavy {fig=i3-03-heavy-carbon-shift width=1}
What the heavier carbon atom does. Left the free molecule, right chromium hexacarbonyl with carbon-13 in all six places. The bands with carbon-13 are computed with one spring. The widths are drawn and not measured.
:::

::: example ex:cbo-heavy-carbon (The same spring, a heavier ball)
Where does the band of carbon monoxide go when carbon-12 is replaced by carbon-13?

*Work it out.* The spring is the same, since both kinds of carbon have the same electrons. Only $\mu$ changes: from 6.857 to 7.173 u. In @eq:cbo-stiffness $k$ stays, so the band goes with $1/\sqrt{\mu}$:

$$\frac{\tilde\nu_{13}}{\tilde\nu_{12}} = \sqrt{\frac{\qty{6.857}{}}{\qty{7.173}{}}} = \qty{0.978}{}$$

2143 becomes 2095, and 2000 becomes 1955.

*Look back.* A band that moves by 0.978 belongs to a motion of carbon against oxygen and of little else. A band that does not move has no carbon in it, or its carbon atom stands still.
:::

In nature about one carbon atom in a hundred is heavy, so a few molecules have *one* heavy carbon monoxide among light ones. Their band lies nearer. In a chromium ion with five carbon monoxide and one nitrogen monoxide the authors find it 33 to 36 cm⁻¹ below the band at 2108 [@bohnenberger2019], and not 47 as one spring would give. That is no failure of the law. The carbon monoxide of one metal do not swing one by one. They swing together, and this is the subject of the last section.
