---
title: What exactly do you mean?
---

How thick is the paper of a book? B. G. pressed her stack between thumb and finger. Suppose that another student lets the pages lie loosely and lays the ruler beside them. The paper is the same, and the number of sheets is the same, but air lies between the sheets, and the stack is thicker (@fig:val-loose-and-pressed). Which of the two has the right thickness?

::: figure fig:val-loose-and-pressed {fig=f3-01-loose-and-pressed width=0.8}
Twelve sheets, two times. The sheets are the same, and the thickness of the stack divided by twelve is not. Drawn, not measured.
:::

Both can be right. Each of them has answered a question, but it was not the same question. One is about sheets with air between them, and the other about sheets that are pressed. Even "pressed" is not enough, for fingers can press lightly or hard. Youden names this as one of the two main reasons why such results differ. People who trade in paper have therefore agreed on a pressure. They put the same load on every stack and then measure [@youden1984, pages 27 to 29].

So before the first reading there is work to do with words.

::: definition def:val-measurand (Measurand) {lean="none: a definition of a word, with nothing to prove"}
The **measurand** is the quantity that you intend to measure. A good description of it says which thing, which property, and under which conditions.
:::

The word sounds odd, and chemists need it often. "Vitamin C" is not a measurand. It is a substance, and you cannot measure a substance, only some property of it. "The mass of vitamin C in 100 mL of this juice" is a measurand. The international dictionary has a note about exactly this mistake [@jcgm2012, 2.3].

## Which water? {#sec:val-which-water}

What is the density of water? Many people know the answer by heart: 1 g/mL. For cooking this will do. Now look at @fig:val-density-of-which-water. From 4 °C upwards each degree makes the water a little less dense.

::: figure fig:val-density-of-which-water {fig=f3-01-density-of-which-water width=0.8}
The density of pure water at the pressure of the air at sea level. The axis begins at 0.992 g/mL, and the whole fall is less than one percent. Data: [@nistfluid2026].
:::

Less than one percent does not sound like much. Is it?

::: example ex:val-water (One mass of water, three volumes)
A flask holds \qty{100}{mL} up to the mark on its neck. We weigh \qty{100.0}{g} of water into it. How high does the water stand at 10, 20 and 30 °C? @fig:val-same-water-in-a-neck shows the three necks.

The volume is the mass divided by the density. At 10 °C it is
$$ V = \frac{\qty{100.0}{g}}{\qty{0.99970}{g/mL}} = \qty{100.03}{mL}. $$
In the same way we find \qty{100.18}{mL} at 20 °C and \qty{100.44}{mL} at 30 °C. From the first to the last it is \qty{0.41}{mL} more.

A neck \qty{1.0}{cm} wide has a cross-section of $\pi \times (\qty{0.50}{cm})^2 = \qty{0.785}{cm^2}$, and \qty{0.41}{mL} is \qty{0.41}{cm^3}. So the water rises by
$$ \frac{\qty{0.41}{cm^3}}{\qty{0.785}{cm^2}} = \qty{0.52}{cm}. $$
We have left out that the glass grows a little too.
:::

::: figure fig:val-same-water-in-a-neck {fig=f3-01-same-water-in-a-neck width=0.8}
The necks of the flask of @ex:val-water, to scale. Nothing was added between the pictures. Only the temperature changed.
:::

Half a centimetre is easy to see. A chemist who fills a flask with cold water from the tap up to the mark, and lets it get warm, has too much water in it. For this reason a volume on a flask has a temperature printed beside it.

And the temperature is not all. The curve holds for pure water with no air in it. Salt makes water denser. Whoever asks for the third decimal of the density has to say which water.

## Until a stranger could do it {#sec:val-until-a-stranger}

How do you make a question sharp? Imagine that you send it to somebody whom you will never meet, and that this person cannot ask back. @fig:val-question-ladder does it for a question about an orange.

::: figure fig:val-question-ladder {fig=f3-01-question-ladder width=1}
A question on its way to a measurand. Under each question stands what a stranger would have to ask back.
:::

"How healthy" is not a quantity, so nobody can lay a unit beside it. "How much vitamin C in an orange" names a quantity, but there are many oranges, and each has a peel, pulp and juice. The third question has one orange and one part of it. Yet a big orange gives more juice and so more vitamin C, even if each mouthful of it has less. The last question asks for a mass in a fixed volume, and it names a time, because vitamin C is slowly lost when the juice stands in the air.

Did we have to go so far? That depends on why you ask. If you ask whether one orange a day is enough, you can stop at the third step. A laboratory that compares two ways to store juice needs the fourth, and perhaps the temperature of the storage too. Each detail costs work, and you put in as many as your purpose needs.

## A limit that no instrument removes {#sec:val-a-limit-of-words}

What happens if you put in too few? Say that a label promises "density at room temperature: 998.2 kg/m³". And say that room temperature may be anything from 18 to 25 °C, the band in @fig:val-room-temperature.

::: figure fig:val-room-temperature {fig=f3-01-room-temperature width=0.8}
A range of temperatures gives a range of densities. All values in the band are "the density of water at room temperature". Data: [@nistfluid2026].
:::

The density is then somewhere between 997.05 and 998.60 kg/m³. This band is 1.55 kg/m³ wide. Now buy the best density meter in the world, one that reads to 0.01 kg/m³. It gives you 997.81 at one place and 998.40 at another, both correct, and the question on the label is no better answered than before. The band does not come from the instrument. It comes from the words.

The dictionary of measurement calls this the [definitional uncertainty]{.idx}. It is the smallest uncertainty that a measurement can have, as long as nobody makes the description better [@jcgm2012, 2.27].

::: example ex:val-how-sharp (How well must the temperature be known?)
We want the density of pure water near 20 °C, and a doubt of \qty{0.05}{kg/m^3} is all that we allow. How well must we know the temperature?

From 19 to 21 °C the density falls from 998.41 to \qty{998.00}{kg/m^3}. That is \qty{0.41}{kg/m^3} for two degrees, or \qty{0.21}{kg/m^3} for one. A doubt of \qty{0.05}{kg/m^3} therefore allows
$$ \frac{\qty{0.05}{kg/m^3}}{\qty{0.21}{kg/m^3}} = \qty{0.24}{} $$
of a degree. So "at 20 °C" is good enough only if the thermometer and the water agree to about a quarter of a degree. @fig:val-how-sharp reads the same from the line.
:::

::: figure fig:val-how-sharp {fig=f3-01-how-sharp width=0.8}
The density read backwards. A doubt of \qty{0.05}{kg/m^3} on the upright axis goes to the line and comes down as a strip of 0.24 degrees. Data: [@nistfluid2026].
:::

This is the other way to use the idea. First decide how sure the result must be. Then you can compute how sharp each condition in the description has to be, and which ones you may forget. In the same example, does it matter if the pressure of the air changes with the weather? Hardly: a change by a twentieth of an atmosphere moves the density of water by about \qty{0.002}{kg/m^3}.

One more thing belongs in a good description, and it is easy to miss. For some quantities the way of measuring is part of the question. "The dry mass of this soil" is such a case. If you dry the soil at a higher temperature or for a longer time, more leaves it. So a chemist writes the temperature and the time of drying into the name of the result. Two laboratories that dry in different ways are both right, and they have measured two different things.

::: check chk:what-do-you-mean
1. Which of these is a measurand, and what is missing in the others: caffeine; the volume of this bottle; the mass of caffeine in one cup of this coffee; the hardness of water?
2. A tank is filled with 50.0 L of water at 10 °C. What is the volume of this water at 30 °C? Use the densities in @fig:val-density-of-which-water.
3. Two students measure how tall a friend is and get 171.0 and 172.5 cm. One measured with shoes. Was there an error in one of the measurements?
4. A label says "density at (20.0 ± 0.1) °C". How wide is the band that this description leaves for water?
:::
