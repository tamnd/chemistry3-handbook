---
title: The Light of a Warm Earth
---

## Everything warm shines {#sec:sky-everything-shines}

A stove that is hot enough glows red. A little less hot, and it is dark. But whoever passes the warm wall of a house on a summer evening still feels it. The light did not stop when the red went away. It moved to a place where our eyes are blind.

Each thing in the room does this, the table, the wall and you. In a warm body the charges are never at rest, and charges that shake send light. The warmer the body is, the more light it sends, and the larger the packets are.

::: definition def:sky-thermal-radiation (Thermal radiation) {lean="none: a definition"}
**Thermal radiation** is the light that a body sends because it is warm.
:::

How does this light share itself out over the spectrum? You can compute it. Not by thinking about stoves, but by thinking about the box of Chapter 1.

::: law law:sky-planck (The light of a warm body) {evidence=lab:sky-bite-from-space lean="none: a law of nature, from the balance in a warm box"}
A body that swallows all light and has the temperature $T$ sends from each square metre, in all directions together and for each step of the wavenumber, the power
$$ M(\tilde\nu, T) = \frac{2\pi hc^2\,\tilde\nu^3}{\mathrm{e}^{x} - 1} \quad\text{with}\quad x = \frac{hc\tilde\nu}{kT}. $$ {#eq:sky-planck}
No body sends more at this temperature, whatever it is made of.
:::

This is the law of Max Planck. It has two halves that pull against each other. Above the line stands $\tilde\nu^3$: large wavenumbers have more room and larger packets. Below the line stands the factor of Boltzmann: large packets are too expensive for a cold body. The first half wins on the left, the second one on the right, and between them is a hill (@fig:sky-warm-curves).

::: figure fig:sky-warm-curves {fig=p5-13-warm-body-curves width=1}
Three warm bodies, at 220, 250 and 288 K, calculated from @eq:sky-planck. The warmer one sends more at *every* place of the spectrum. The curves never cross.
:::

::: derivation der:sky-planck (From the box to the law) {lean="none: an argument about rates and a count of waves"}
Take the closed box of Chapter 1, where the walls, the gas and the light have the same temperature.

*How full is one wave?* The balance of the box gave the number of molecules that light calls down for each one that falls by itself: $1/(\mathrm{e}^x-1)$. A molecule that falls by itself can put its packet into any wave that fits. One that is called adds it to a wave that is there. The more packets a wave holds, the more often it calls, in equal steps. So this number is also the mean number of packets in one wave.

*How many waves are there?* For this one counts the standing waves in a box, as one counts the tones of a room. The result is $8\pi\tilde\nu^2$ waves for each unit of volume and each step of the wavenumber. We take it from physics and do not derive it here.

*How much energy is in the box?* Waves times packets times the size of a packet:
$$ u = 8\pi\tilde\nu^2\cdot\frac{1}{\mathrm{e}^x-1}\cdot hc\tilde\nu = \frac{8\pi hc\,\tilde\nu^3}{\mathrm{e}^x-1}. $$ {#eq:sky-box-of-light}

*How much comes out of a small hole?* The light runs with the speed $c$. One half of it runs away from the hole, and the other half comes at a slant, which takes one half once more. So $M = \tfrac14 cu$, and that is the law.

*And what has a hole to do with a wall?* Light that falls into a small hole is lost inside. So the hole is a perfect swallower. If a black plate of the same temperature sent more or less light than the hole, one of the two would become warmer by itself when they look at each other. This does not happen.
:::

A real wall, a leaf or a lake is not black for our eyes, but for infrared light most of them are nearly so. Sand and rock miss a few parts in a hundred at some places. We come back to this at the end of the section.

::: example ex:sky-top-of-the-hill (Where is the top of the hill?)
Where do you find most light when you go along the spectrum of a body of 288 K?

*First a guess.* The mean energy that heat gives is $kT$, and at 288 K this is 200 cm⁻¹. The factor $\tilde\nu^3$ moves the hill to larger packets. Perhaps to three times as much?

*The sum.* You need the largest value of $x^3/(\mathrm{e}^x-1)$. Try some numbers: for $x$ = 2.5 it is 1.397, for 2.8 it is 1.421, for 3.0 it is 1.415. The top is at $x$ = 2.82. That is $\tilde\nu = 2.82\times200 = 565$ cm⁻¹. The rule for every body is
$$ \tilde\nu_\text{top} = \qty{1.961}{}\ \mathrm{cm^{-1}\,K^{-1}}\times T. $$ {#eq:sky-top}

*The trap.* Most books say that the hill of a body of 288 K has its top at 10.1 µm, and that is 994 cm⁻¹. Both are right. "Most light" needs a step. One step of the wavenumber is not always the same piece of wavelength. At the left end 1 cm⁻¹ is a wide piece of micrometres, and at the right end a narrow one. If you draw the light for each micrometre, the hill has another shape and its top is at
$$ \lambda_\text{top} = \frac{2898\ \text{µm K}}{T}. $$ {#eq:sky-top-in-micrometres}

*What this means:* a hill belongs to its axis. Before you say "it shines most at", say on which axis you look.
:::

Add up all the light under the curve, and you find how much a square metre sends in all: $\sigma T^4$ with $\sigma = 5.67\times10^{-8}$ W m⁻² K⁻⁴. At 288 K it is 390 W, as much as a few lamps of the old kind. Of all this light, not one part in a million has a colour that an eye can see.

## Thirteen strips {#sec:sky-thirteen-strips}

Now down from the wall and up to the satellite. Aqua flies around the Earth from pole to pole, and one of its instruments, AIRS, takes the infrared light of the Earth apart into 2378 narrow pieces [@nasaairs2026]. In September 2024 it flew over the north of Russia at nearly the same time as a small satellite of another kind, PREFIRE. A team compared the two. For this they put the light of AIRS into the same broad strips that the small satellite uses, and they gave the numbers away for everyone [@chen2026prefire]. We take thirteen of these strips (@fig:sky-thirteen-strips).

::: figure fig:sky-thirteen-strips {fig=p5-13-thirteen-channels width=1}
The heat light over the north of Russia (63.0° N, 43.4° E) on 7 September 2024 at 23:44 world time, as steps. The full steps are mostly measured. The hatched ones on the left come from a calculation. The thin curves are warm bodies. The numbers are from the open record [@chen2026prefire].
:::

Lay your finger on the curve of 280 K and go from right to left. On the right the steps follow it. At 1032 cm⁻¹ there is a notch. Then they follow it again, down to 818. And then they fall: 766, 719, 677, 641. On the left they come back slowly.

Before you read anything out of this picture, ask how it was made. Two things in it are not measured.

- *The left end.* AIRS stops at 15.4 µm, which is 650 cm⁻¹. What lies to the left of it, somebody has filled in with a calculation. It has learned from many spectra how the light on the left goes together with the light on the right [@huang2008]. We draw these steps hatched.
- *All directions.* The instrument looks in one direction at a time. The step from there to all directions is a calculation, too.

So the right half of the bite is seen, and the left half is said. We will build on the right half.

## The temperature of a strip {#sec:sky-temperature-of-a-strip}

The curves of warm bodies never cross. So there is exactly one temperature for each brightness. You may turn the law around and use it as a thermometer.

::: definition def:sky-brightness-temperature (Brightness temperature) {lean="none: a definition"}
The **brightness temperature** of a piece of the spectrum is the temperature of the warm body that would send exactly as much light there.
:::

For a narrow strip with the middle $\tilde\nu$, the width $\Delta\tilde\nu$ and the light $F$, you put the numbers into @eq:sky-planck and solve for $T$. With wavenumbers in cm⁻¹ and $F$ in W/m² one gets
$$ T = \frac{\qty{1.4388}{}\,\tilde\nu}{\ln(1+q)} \quad\text{with}\quad q = \frac{\qty{3.742e-8}{}\;\tilde\nu^3\,\Delta\tilde\nu}{F}. $$ {#eq:sky-strip-to-temperature}

::: example ex:sky-colder-in-the-bite (Colder in the bite)
Two strips over the same place, in the same second. The strip from 658.4 to 697.1 cm⁻¹ sends 6.21 W/m². The one from 846.5 to 911.6 sends 19.17 W/m². Which temperature does each one show?

*The bite.* The middle is 677.8 and the width 38.7 cm⁻¹. Then
$$ q = \frac{\qty{3.742e-8}{}\times\qty{677.8}{}^3\times\qty{38.7}{}}{\qty{6.21}{}} = \qty{72.6}{} \quad\text{and}\quad T = \frac{\qty{1.4388}{}\times\qty{677.8}{}}{\ln \qty{73.6}{}} = 227\ \mathrm{K}. $$

*The other one.* The middle is 879.1 and the width 65.1 cm⁻¹. So $q$ = 86.4, and $T$ = 283 K.

*What this means:* one strip says 10 °C, which is a cool night in September. The other one says 46 degrees *below* zero. No such place was there on the ground that night. The light in the bite does not come from the ground.
:::

That is the answer to the forecast: at 667 the Earth looks colder, by more than 50 degrees. @fig:sky-strip-temperatures shows all thirteen.

::: figure fig:sky-strip-temperatures {fig=p5-13-temperature-of-each-channel width=1}
The same strips as temperatures. Open points: filled in by a calculation. From 790 to 1185 cm⁻¹ the strips see the ground, with one exception at 1032. Between 624 and 697 they see something at 226 K.
:::

A word on honesty. The number is a brightness temperature, and it is only as good as the sentence "the thing down there swallows all light". If a rock sends 95 of 100 parts at 879 cm⁻¹, it looks 3 degrees too cold there. That is an error one has to keep in mind. But no rock makes 56 degrees.

::: check chk:sky-which-strip-is-cold
@fig:sky-check-cold shows the thirteen strips over a snowy place in Canada in December. Two of them have a letter.

1. Step A is lower than step B. Does A show the colder place? Use the curves.
2. Read both temperatures as well as you can.
3. The strips from 790 to 988 all show about 247 K. What do they see?
:::

::: figure fig:sky-check-cold {fig=p5-13-check-which-channel-is-cold width=1}
For @chk:sky-which-strip-is-cold. The heat light over a place in the north of Canada (60.3° N, 96.2° W) on 7 December 2024, with warm bodies from 210 to 250 K [@chen2026prefire].
:::
