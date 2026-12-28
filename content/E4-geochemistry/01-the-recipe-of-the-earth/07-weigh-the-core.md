---
title: Weigh the Core
---

**Not yet tested by a person.** This lab needs a pencil, a calculator and about 45 minutes. The time is a guess. So far only a program has done it.

Now it is your turn. Four numbers that others have measured go in, and the density of a thing that nobody has touched comes out.

::: lab lab:wtc-weigh-the-core (Weigh the core) {kind=data data=E4/planet-sheets materials=none}

*The question.* How dense is the core of the Earth, and how much does the answer change if one of the numbers is a little wrong?

*Before you start.* Write down two guesses. If the border of the core lay 100 km deeper, the core would be (denser / less dense). The change would be about ______ percent.

| | Radius in km | Mean density in kg/m³ | Radius of the core in km | Turning number $k$ |
| :--- | ---: | ---: | ---: | ---: |
| Earth | 6371 | 5513 | 3481 | 0.3307 |
| Mars | 3390 | 3934 | 1660 | 0.3644 |

: The numbers for the lab. Radius and mean density are from the fact sheets [@nasaplanets2026], the turning numbers from [@sossi2025; @wikipediainertiafactor2026], and the radius of the core from [@wikipediaoutercore2026; @wikipediamars2026]. For Mars we took a value in the middle.

*What you do.*

1. Compute $q$, the radius of the core divided by the radius of the planet. Then compute $q^2$, $q^3$ and $q^5$. Keep four digits.
2. Compute $u = k/0.4$.
3. Find the mantle: $s = (u - q^2)/(1 - q^2)$. Multiply $s$ by the mean density.
4. Find the core: $c = \left(1 - s\,(1 - q^3)\right)/q^3$. Multiply $c$ by the mean density.
5. Find the share of the mass in the core: $c\,q^3$.
6. *Test yourself.* Compute $c\,q^5 + s\,(1 - q^5)$. It must give $u$ again. If it does not, look for the mistake before you go on.
7. Now make the border 100 km deeper. The core of the Earth then has a radius of 3381 km. Do the steps 1 to 5 again.
8. Make it 100 km higher, with 3581 km. Do them once more.
9. Do the steps 1 to 6 for Mars.

*Questions.*

- *(a)* Which densities do you get for the Earth?
- *(b)* What do 100 km do to the density of the core, and what to its share of the mass? Were your guesses right?
- *(c)* The density goes up and the share goes down. How can both be true?
- *(d)* What do you find for Mars? The best share from other work is 0.204 ± 0.015 [@sossi2025].
- *(e)* How well is the border of the Earth's core known, and so which of your four numbers is *not* the problem?

*What we found with a program.*

*(a)* 4150 kg/m³ for the mantle and 12,500 for the core. The share is 37.0 percent. You may get some units more or less in the third digit. The rounding of $q^5$ does this.

*(b)*

| Border at | Mantle | Core | Share of the mass |
| :--- | ---: | ---: | ---: |
| 2790 km | 4120 | 11,980 | 38.6 % |
| 2890 km | 4150 | 12,500 | 37.0 % |
| 2990 km | 4180 | 13,080 | 35.5 % |

: The three runs for the Earth, in kg/m³.

A border that is wrong by 100 km changes the density of the core by 4 to 5 percent.

*(c)* The smaller core has to do nearly the same work with less room. So it must be denser. But it sits closer to the centre, and there it lowers the turning number better. So a little less mass is enough.

*(d)* 3470 kg/m³ for the mantle, 7390 for the core and a share of 22 percent. That is a little too much, as it was for the Earth, and for the same reason (@sec:wtc-too-much). In a small planet squeezing does less, so the mistake is smaller.

*(e)* The border is known within some kilometres [@wikipediaoutercore2026]. It is not the problem, and neither are the mass and the turning number. The weak point is the model with only two densities.

*What it does not show.* The lab gives a density and no element. A core of 12,500 kg/m³ could be of many metals. What it is made of comes from the stones of the sky and from the balance in @sec:wtc-the-rest.
:::

**Change one thing.** Take the numbers of the Earth, and let $k$ be 0.36. What happens to the core? And at which $k$ do both densities become equal?
