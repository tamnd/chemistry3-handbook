---
title: Three Crystals, One Formula
---

## Mud becomes a rock with garnet {#sec:gba-mud}

Rivers carry clay (@def:wea-clay-mineral) into the sea. It settles as mud, more mud lies down on top, and the mud becomes a stone. Now let two continents push against each other. The stone goes down, gets hot and is squeezed. What happens to clay at 500 °C and 5000 bar?

It does not melt. Wet granite begins to melt at about 650 °C and is among the first rocks to do so [@wikipediametamorphism2026]. Long before that, the crystals in the solid stone change into others. The water of the clay leaves. New minerals grow: first fine mica, then mica that you can see, then garnet.

::: definition def:gba-metamorphism (Metamorphism) {lean="none: a definition, with nothing to prove"}
**Metamorphism** is the change of a rock into a rock with other minerals or another fabric, in the solid state, by heat, pressure or hot fluids. The rock itself stays solid all the time.
:::

::: figure fig:gba-clay-becomes-schist {fig=e4-06-clay-becomes-schist width=1}
One mud at four stations: slate, phyllite, schist and gneiss. The grains become larger from left to right. The drawings show what the eye sees and are no portraits of real stones.
:::

@fig:gba-clay-becomes-schist shows the four stations. *Slate* splits into thin plates, and roofs are made of it [@wikipediaslate2026]. *Phyllite* has a soft shine from mica that is still too small to see [@wikipediaphyllite2026]. In *schist* you see the mica with the naked eye, all plates in one direction [@wikipediaschist2026]. *Gneiss* has light and dark bands [@wikipediagneiss2026]. The order says "hotter", and a geologist reads it with one look. But how hot? For a number we need chemistry.

An old experiment shows that heat and pressure can do such things. About two hundred years ago James Hall shut chalk up in a piece of a cannon barrel and heated it in the furnace of an iron works. In the open, chalk would have lost its carbon dioxide and become quicklime. In the closed barrel it became a stone that looked much like marble [@wikipediametamorphism2026]. *That was his job, and it is no recipe: a closed hot vessel can burst.*

## The same atoms, three times {#sec:gba-same-atoms}

Some of the new minerals are made of nothing but aluminium, silicon and oxygen, $\ce{Al2SiO5}$. This one formula has three crystals.

| crystal | what you see | where the name comes from |
| --- | --- | --- |
| kyanite | blue blades | Greek for dark blue |
| andalusite | thick columns, often pink | Andalusia, and that was a mistake: the first stones came from a village in the province of Guadalajara, much further north |
| sillimanite | fine needles and threads | Benjamin Silliman, an American chemist |

Table: Three crystals of $\ce{Al2SiO5}$ [@wikipediakyanite2026; @wikipediaandalusite2026; @wikipediasillimanite2026].

How can one formula have three crystals? Look at the aluminium. In all three, one half of it sits between six oxygen ions. The other half has six neighbours in kyanite, five in andalusite and four in sillimanite [@zhu2012].

::: figure fig:gba-three-structures {fig=e4-06-three-structures width=1}
The two kinds of aluminium in each of the three crystals, drawn flat, and the volume of one mole. More neighbours in a small space: that is kyanite.
:::

Under the pictures stands the volume of one mole. Kyanite needs 44.15 cm³. Andalusite needs 51.52 cm³ for the same atoms, one sixth more [@robie1995]. Now think of Le Chatelier's old rule. Press on all three, and the smallest one wins. That is kyanite. Heat all three, and the ones with more entropy win. Those are the other two.

## A map with three countries {#sec:gba-three-countries}

Let us make this exact. At a chosen temperature the tables give the Gibbs energies at 1 bar. For each 0.1 GPa the energy of a crystal climbs by its volume times this pressure (@eq:gib-slopes). A handy fact: *1 GPa times 1 cm³ is 1 kJ*. So kyanite climbs by 4.4 kJ for 0.1 GPa, and andalusite by 5.2 kJ. At some pressure the two are equal, and there the border runs.

We assume that the volumes stay the same. Crystals become a little smaller under pressure and a little larger with heat, and the two effects partly cancel. For a first map this is good enough.

::: figure fig:gba-three-fields {fig=e4-06-three-fields width=1}
Which crystal of $\ce{Al2SiO5}$ has the lowest Gibbs energy at each temperature and pressure. The lines are a model from the tables of [@robie1995], with constant volumes. All three meet in one point.
:::

@fig:gba-three-fields is the result. We call 1 GPa what weather people would call 10,000 bar. Kyanite has the high pressures, sillimanite the high temperatures, and andalusite the corner with little depth and little heat.

The three lines meet at 532 °C and 0.41 GPa. This is a triple point, as you know it from ice, water and steam (@def:ice-triple-point). There all three crystals can stay together. With one more degree or one more bar, at least one of them must go, and mostly two. The phase rule says the same (@eq:ice-phase-rule): one component, three phases, no freedom left.

::: example ex:gba-three-side-by-side (Three crystals side by side)
In a rock all three crystals lie side by side, and no one of them eats another. How deep was the rock, and how fast did it get warmer on the way down?

*The place.* It was at the triple point: 532 °C and 0.41 GPa.

*The depth.* A column of rock of the density $\rho$ and the height $h$ presses with $\rho g h$. With $\rho = \qty{2.9}{g/cm^3}$ we get $h = 0.413 \times 10^{9}/(2900 \times 9.81) = \qty{14500}{m}$, or 14.5 km.

*The warmth.* The surface has about 15 °C. So it gets $(532 - 15)/14.5 = 36$ °C warmer for each kilometre. Near the surface of a continent 25 to 30 °C is usual [@wikipediageothermal2026]. This place was warmer than most.

*Is it probable?* A rock that hits one point of the map exactly must be rare. The three are seldom found together [@wikipediaandalusite2026], and then one or two of them can be left over from earlier times. So before you use this point, you must know that the three grew together.
:::

## One crystal is a bound {#sec:gba-bound}

A single crystal gives no point. It gives a country. Is this worth anything? Yes. If you find only andalusite and it was in balance, then the pressure was below 0.41 GPa, because nowhere does its field reach higher. That is less than 15 km of rock. If you find sillimanite, the temperature was above 532 °C. Two crystals side by side put you on a border.

And kyanite? By itself it bounds neither number. At 300 °C you find it above 0.15 GPa already, and at 800 °C only above 0.95. For kyanite you need a second witness, and the next sections call one.

::: check chk:gba-which-field
@fig:gba-check-which-field shows four rocks on the map.

1. Which crystal does each hold?
2. In which rock can two of them live side by side?
3. Which of A and C is certainly from deeper?
4. The rock D comes up quickly without cooling much. Which country does it pass on the way?
:::

::: figure fig:gba-check-which-field {fig=e4-06-check-which-field width=1}
For the check above. The four rocks are invented.
:::

## How sure are the borders? {#sec:gba-how-sure-borders}

Now a warning. The Gibbs energies of the three crystals are nearly the same. At 800 K kyanite and andalusite differ by 3.0 kJ in more than 2000. The report gives each of the energies at room temperature with a doubt of about 2 kJ [@robie1995]. So the doubt is as large as the whole difference! With nothing but tables the border could lie nearly anywhere.

Why do we use it all the same? Because other people tested it by direct trial. You put two of the crystals into a press at a known pressure and temperature, wait, and look which one grows. One such study puts the triple point at 0.42 GPa and 530 °C [@wikipediakyanite2026]. The table gives 532 °C and 0.41 GPa, which is close. It is no pure measurement of heat either: among the sources of the report stands a paper on just this triple point.

Keep the lesson: *a small difference of large numbers needs a direct test.*
