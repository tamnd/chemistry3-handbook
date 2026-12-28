---
title: Tables
---

Nine tables that several chapters share. The numbers are those of the chapters, with the digits of their sources, and each table says where it comes from. For a solid that somebody has made, "the" value does not exist. There is only the value of a piece. So read each number as an example, and look for the state in brackets.

## A. Eleven bars of one class {#sec:m3-table-bars}

A class pulled these bars until they broke, and put all its numbers on a page that everybody may use [@schuster2026]. We computed the four columns from its files (@lab:tou-eleven-bars).

| Bar | Young's modulus / GPa | Yield strength / MPa | Tensile strength / MPa | Longer at the break / % |
| :---------------- | ---: | ---: | ---: | ---: |
| steel 1018, first | 163 | 390 | 405 | 12.6 |
| steel 1018, second | 150 | 378 | 394 | 13.8 |
| steel 4130, first | 247 | 337 | 452 | 34.5 |
| steel 4130, second | 142 | 364 | 486 | 32.0 |
| brass, first | 104 | 304 | 386 | 40.0 |
| brass, second | 80 | 254 | 333 | 37.8 |
| brass, third | 93 | 274 | 363 | 27.0 |
| copper, first | 88 | 197 | 209 | 21.1 |
| copper, second | 78 | 253 | 260 | 21.8 |
| aluminium alloy, first | 66 | 274 | 311 | 18.2 |
| aluminium alloy, second | 65 | 223 | 261 | 14.5 |

The first column is the weak one. All steels have a modulus near 200 GPa, so 247 and 142 say more about the test than about the steel (@sec:tou-modulus-wanders).

## B. Solids on the map {#sec:m3-table-map}

The six solids of the poles first. The last two columns are for the bet of Chapter 5: a round pole on supports 50 cm apart, which bends by 10 mm under 100 N. They count the stiffness only. The pole of steel would stay bent under this load, and to spring back it needs 8.0 mm and 198 g (@sec:idx-two-limits).

| Solid | Density / g/cm³ | Modulus / GPa | Strength / MPa | Thickness / mm | Mass / g |
| :-------------------------- | ---------: | ---------: | -----------------: | ----------: | -------: |
| steel 1025 | 7.86 | 200 | 248, yields | 7.2 | 159 |
| titanium alloy Ti-6Al-4V | 4.43 | 110 | 827, yields | 8.3 | 121 |
| aluminium alloy 6061-T6 | 2.71 | 68.3 | 248, yields | 9.4 | 94 |
| magnesium alloy AZ31B-H24 | 1.77 | 44.8 | 200, yields | 10.4 | 76 |
| lodgepole pine, along the grain | 0.46 | 9.2 | 65, breaks when bent | 15.5 | 43 |
| carbon fibre in resin, along the fibre | 1.6 | 181 | 1240, breaks | 7.4 | 34 |

And the others of the map, without its three foams (@sec:idx-foam):

| Solid | Density / g/cm³ | Modulus / GPa | Strength / MPa |
| :------------------------ | -------------: | -------------: | --------------------: |
| copper, soft | 8.92 | 110 | 70, yields |
| alumina | 3.98 | 416 | 267, breaks |
| window glass | 2.53 | 47.7 to 83.6 | 41, breaks |
| concrete | 2.4 | 30 | 2 to 5, breaks |
| diamond | 3.53 | 1220 | |
| white oak, along the grain | 0.76 | 12.3 | 105, breaks when bent |
| balsa, along the grain | 0.18 | 3.4 | 21.6, breaks when bent |
| glass fibre in resin | 1.8 | 17.2 to 46.1 | |
| polyethylene, dense | 0.93 to 0.97 | 0.97 to 1.38 | 26 to 33 |
| polycarbonate | 1.2 to 1.22 | 2.0 to 2.4 | 55 to 75 |
| nylon 66 | 1.15 | 2.93 | 75 to 85 |
| polystyrene | 1.05 | 3.0 to 3.5 | |
| rubber | 0.91 to 1.2 | 0.01 to 0.1 | |

The metals are from a handbook for aircraft [@milhdbk1994a; @milhdbk1994b], the woods from the handbook of a forest laboratory [@woodhandbook2021], and alumina from a review [@munro1997]. The rest is from pages that collect numbers [@wikipediayoungsmodulus2026; @wikipediatensilestrength2026; @wikipediaspecificmodulus2026; @wikipediaspecificstrength2026; @wikipediahdpe2026; @wikipediapolycarbonate2026]. The woods hold 12 percent of water. A toughness goes with a kind of solid and not with a name: $\qty{0.75}{MPa.m^{1/2}}$ for glass, and 14 to 28 for alloys of aluminium [@wikipediafracturetoughness2026].

## C. How long a bar lives {#sec:m3-table-fatigue}

Bars that were pulled and pushed by equal amounts until they broke [@grover1951]. Each line is the life of one bar. The next bar may live twice as long, or half as long (@ex:tir-scatter). One bar of the aluminium alloy is left out. It broke at 276 MPa after 12,000 loads, but not at the place where all the others broke (@lab:tir-bars-that-tired).

| Highest stress / MPa | Loads, aluminium 24S-T3 |
| ---: | ---: |
| 345 | 13,100 |
| 276 | 53,000 |
| 207 | 305,700 |
| 172 | 1,169,000 |

| Highest stress / MPa | Loads, steel SAE 4130 |
| ---: | ---: |
| 517 | 8,400 |
| 448 | 98,800 |
| 379 | 246,000 |
| 345 | 1,530,800 |
| 328 | 3,874,800 |
| 310 | 13,657,000, not broken |

## D. Four diodes {#sec:m3-table-diodes}

The gap is computed from the wavelength with @eq:jnc-colour. The voltage is the one at which the diode begins to glow. Wavelengths and voltages are the typical values of a teaching unit [@andre2014].

| Colour | Wavelength / nm | From the colour / eV | From the voltage / eV | Difference / eV |
| :----- | ---: | ---: | ---: | ---: |
| red | 623 | 1.990 | 1.78 | −0.21 |
| orange | 586 | 2.116 | 1.90 | −0.22 |
| green | 567 | 2.187 | 2.00 | −0.19 |
| blue | 467 | 2.655 | 2.45 | −0.20 |

## E. Solids in a field, and in light {#sec:m3-table-field}

The energy is the most that one cubic decimetre holds at the field that breaks it, computed with @eq:fie-energy from the two columns before it [@wikipediapermittivity2026; @wikipediadielectric2026].

| Insulator | $\varepsilon_\mathrm{r}$ | Field that breaks it / MV/m | Energy / J/dm³ |
| :------------------------ | ---: | ---: | ---: |
| air | 1 | 3 | 0.04 |
| polyethylene, thick | 2.25 | 19 | 3.6 |
| polyethylene, the best thin film | 2.25 | 160 | 255 |
| PTFE, thin film | 2.1 | 173 | 280 |
| mica | 5 (3 to 6) | 118 | 310 |
| silica, a film of 1 µm | 3.9 | 500 | 4300 |

Thick or thin counts for more than the name. Office paper has 1.4 and window glass about 7 in the first column.

The refractive index is for yellow light of 589 nm [@polyanskiy2024].

| Solid or liquid | $n$ | Solid | $n$ |
| :---------------- | ---: | :---------------- | ---: |
| ice | 1.310 | salt | 1.544 |
| water | 1.333 | sapphire | 1.768 |
| MgF₂ | 1.378 | ZnO | 2.003 |
| fused silica | 1.458 | diamond | 2.417 |
| window glass | 1.523 | rutile | 2.613 |

For crystals with two indices the table has the one for the ordinary ray.

## F. Magnets {#sec:m3-table-magnets}

The limit is what the saturation allows at best @eq:dom-limit. The last two columns say what the magnets of a certain time reached. The numbers are from [@skomski2001; @jones2022; @constantinides2012; @sagawa1984].

| Solid | $\mu_0 M_\mathrm{s}$ / T | Order ends / °C | Limit / kJ/m³ | $H_\mathrm{c}$ / kA/m | Reached / kJ/m³ |
| :---------------- | ---: | ---: | ---: | ---: | ---: |
| iron | 2.15 | 770 | 920 | 0.16 | below 0.4 |
| barium ferrite, 1954 | 0.47 | 469 | 44 | 175 | 29 |
| SmCo₅, 1970 | 1.07 | 747 | 228 | 2000 | 151 |
| Nd₂Fe₁₄B, 1984 | 1.61 | 312 | 516 | 960 | 290 |

Two metals more: the order of cobalt ends at 1127 °C and that of nickel at 358 °C.

## G. Solids and heat {#sec:m3-table-heat}

Near room temperature, where nothing else is said. $\lambda_\mathrm{th}$ says how well heat flows, $\alpha_\mathrm{L}$ how much the solid grows with each kelvin.

| Solid | $\lambda_\mathrm{th}$ / W/(m K) | $\alpha_\mathrm{L}$ / 10⁻⁶ K⁻¹ |
| :------------------------ | ---: | ---: |
| diamond | 2320 | 1.0 |
| silver | 429 | 19.2 |
| copper | 401 | 16.7 |
| aluminium nitride | 272 | |
| aluminium | 237 | 23.0 |
| silicon | 149 | 2.3 |
| carbon steel | 46 (100 °C) | 13.2 |
| alumina | 33 | 4.6 |
| stainless steel | 14.3; 16.3 (100 °C) | 15.9 |
| fused silica | 1.38 | 0.52 |
| borosilicate glass | 1.2 (90 °C) | 3.3 |
| soda-lime glass | 0.7 to 1.3 | 9.0 |
| acrylic plastic | 0.17 to 0.20 | 75 |
| mahogany, across the grain | 0.16 | |

Sources: [@ho1972; @munro1997; @duarte2021; @shelton1934; @hust1984; @corning2015; @schott2026; @corruccini1961; @wikipediathermalconductivities2026; @wikipediasodalimeglass2026]. With a strength of 45 MPa the sudden jump that a glass bears is about 54 K for soda-lime, 173 K for borosilicate and 1000 K for fused silica @eq:xpn-shock. A scratch makes all three numbers smaller.

## H. Griffith's threads {#sec:m3-table-threads}

Threads of one glass, pulled until they broke, in the order from thick to thin [@griffith1921; @katz2000]. He measured in inches and pounds, and the table has his numbers in our units.

| Thickness / µm | Strength / MPa | Thickness / µm | Strength / MPa |
| ---: | ---: | ---: | ---: |
| 1016 | 172 | 24.1 | 807 |
| 107 | 292 | 19.0 | 924 |
| 70.6 | 350 | 17.8 | 1131 |
| 57.1 | 442 | 15.2 | 1276 |
| 50.8 | 549 | 14.2 | 1062 |
| 47.0 | 610 | 12.7 | 1344 |
| 44.4 | 570 | 9.7 | 1600 |
| 35.6 | 587 | 6.6 | 2289 |
| 33.5 | 686 | 4.2 | 3434 |
| 29.2 | 612 | 3.3 | 3385 |

A later reader finds it surprising that the strength climbs so smoothly [@katz2000]. Take the table as history of one glass and one hand (@sec:tou-griffiths-threads).

## I. The energy behind a kilogram {#sec:m3-table-energy}

What was spent until one kilogram of new material was ready. Two honest counts can differ by a factor of two (@sec:las-trust), so all these numbers deserve the word "about".

| Material of a pole | MJ/kg | Metal in a device | MJ/kg |
| :------------------------ | ---: | :---------------- | ---: |
| steel | 20.1 | cobalt | 128 |
| new titanium | 703 | neodymium, as its oxide | 344 |
| aluminium alloy | 155 | indium | 1720 |
| new magnesium | 265 | silver | 3280 |
| pine | 8.5 | palladium | 72,700 |
| carbon fibre in resin | 153 | gold | 208,000 |

Steel, aluminium and pine are as sold [@wikipediaembodiedenergy2026]. Magnesium, titanium and the whole right side are from one large study [@nuss2014]. Its gold, silver and palladium are metal as it is sold, with some old metal in it, and neodymium metal needs more than its oxide. In the carbon fibre we count two thirds of new fibre and leave out the resin [@eslamifarsani2026].
