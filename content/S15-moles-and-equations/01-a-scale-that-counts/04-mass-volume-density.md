---
title: Mass, volume and density
---

How thick is the foil in your kitchen? Hold a ruler against its edge, and you see nothing between two marks. The foil is much thinner than the smallest step of the ruler. But you can weigh it. And from the mass you can find the thickness, if you know one more number.

## What one cubic centimetre weighs {#sec:gra-density}

Cut three cubes of the same size, each 1 cm long, 1 cm wide and 1 cm high. One is water in a thin box, one is aluminium, and one is gold. @fig:gra-three-cubes shows them on three scales [@robie1995].

::: figure fig:gra-three-cubes {fig=s15-01-three-cubes width=1}
Three cubes of 1 cm³ each. They have the same size and not the same mass. The box around the water is not counted.
:::

The size is the same, and the masses are far apart. So the mass of 1 cm³ is a mark of the material. A thief can paint a cube of aluminium with gold colour. A scale finds him out in a second.

::: definition def:gra-density (Density) {lean="none: a definition, with nothing to prove"}
The density of a material is the mass of one cubic centimetre of it. You find it when you divide the mass of a piece by its volume:
$$ \rho = \frac{m}{V}. $$ {#eq:gra-density}
The unit is g/cm³, "gram for each cubic centimetre". The sign $\rho$ is a Greek letter, and you say "rho", like "row".
:::

The density also says what floats. A lump sinks in water when its density is larger than that of water, 1.00 g/cm³. @fig:gra-sink-or-float has three cubes in a glass.

::: figure fig:gra-sink-or-float {fig=s15-01-sink-or-float width=0.85}
Three cubes in water. Ice at 0 °C has 0.92 g/cm³ [@iapws2009] and floats, and most of it is below the surface. Aluminium and gold sink.
:::

## Let the units lead you {#sec:gra-units}

There are three sums with mass, volume and density. Many books give you a triangle to cover with a finger. You do not need it, and you would have to learn it by heart. Ask what the number *says*. Aluminium has 2.70 g in each cubic centimetre. So 10 cm³ have ten times as much, 27.0 g. And how many cubic centimetres are in 27.0 g? As many as 2.70 g fits into 27.0 g, and that is 10.

The units tell you when you are right, as @fig:gra-units-lead shows. If you want cm³ and the units give something else, you have turned the sum upside down.

::: figure fig:gra-units-lead {fig=s15-01-units-lead width=1}
Two sums in words, with numbers, and with units only. A unit above the line and the same unit below it cancel.
:::

## The thickness of a foil {#sec:gra-foil}

::: example ex:gra-how-thick-is-foil (How thick is the foil?)
A square of kitchen foil is 10.0 cm long and 10.0 cm wide. It has a mass of 0.43 g. How thick is it?

*Guess.* Is it thicker or thinner than a hair? A hair is 0.06 mm to 0.08 mm thick [@bionumbershair2026].

*Solve.* From the mass find the volume. One cubic centimetre has 2.70 g:
$$ V = \frac{\qty{0.43}{}\ \text{g}}{\qty{2.70}{}\ \text{g/cm}^3} = \qty{0.16}{}\ \text{cm}^3. $$
The foil is a flat box. Its volume is the area times the thickness, and the area is $10.0 \times 10.0 = 100$ cm². So the thickness is the volume divided by the area:
$$ \frac{\qty{0.16}{}\ \text{cm}^3}{100\ \text{cm}^2} = \qty{0.0016}{}\ \text{cm} = \qty{1.6e-3}{}\ \text{cm}. $$

*Look back.* That is 0.016 mm, or 16 µm. (One micrometre, 1 µm, is a thousandth of a millimetre.) The foil has about a quarter of the thickness of a hair. Makers say the same number: household foil is typically 0.016 mm thick [@wikipediaaluminiumfoil2026].
:::

::: figure fig:gra-foil-from-mass {fig=s15-01-foil-from-mass width=1}
From a mass to a volume, and from the volume to a thickness. The box on the right is drawn far too thick.
:::

In one line, with $d$ for the thickness and $A$ for the area, this is $d = m / (\rho A)$. You have measured a length with a scale. No ruler in the house can do that.

How many atoms is that? @fig:gra-three-views-foil shows the foil in three views. Give each atom of aluminium a small cube of its own. From the density and the mass of one atom, the edge of such a cube is $2.55 \times 10^{-8}$ cm. (@exr:gra-atoms-in-the-foil shows how.) So $(1.6 \times 10^{-3}) / (2.55 \times 10^{-8})$, or about 60,000 atoms, lie one on another. That is thin for a foil and high for a tower: it has more floors than our bag of rice has grains.

::: figure fig:gra-three-views-foil {fig=s15-01-three-views-foil width=1}
One foil in three views. Only a few of the layers of atoms are drawn. The atoms sit closer together in the real metal than in this simple picture.
:::

::: check chk:mass-volume-density
1. A stone has 54 g and a volume of 20 cm³. What is its density? Does it sink?
2. What is the mass of 5.0 cm³ of gold?
3. You fold the foil of the example once. What happens to its mass, its thickness and its density?
4. Two cubes have the same mass. One is gold, and one is aluminium. Which one is larger, and how many times as large is its volume?
:::
