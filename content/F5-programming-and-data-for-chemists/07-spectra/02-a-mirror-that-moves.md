---
title: A mirror that moves
---

Drop two stones into a pond. Where the rings meet, the water rises twice as high in some places, and in others it stays flat. Light does the same. Two beams that come from one lamp and take two ways can add up, and they can put each other out. An infrared spectrometer makes a record of this and of nothing else.

## Two ways to one detector {#sec:fou-two-ways}

@fig:fou-two-mirrors shows the inside of the instrument from above. The light of the lamp falls on a plate that lets one half through and throws the other half to the side, the *beam splitter*. Each half meets a mirror and comes back. The plate joins the two again, and they go on together through the sample to the detector. The arrangement is named after Albert Michelson [@wikipediamichelson2026].

::: figure fig:fou-two-mirrors {fig=f5-07-two-mirrors width=1}
The interferometer from above. One mirror stands still. The other one is moved by the distance $d$, and the light on this way goes there and back, so its way gets longer by $2d$. A drawing, not to scale.
:::

If both ways are equally long, the two halves arrive in step. Crest meets crest, and the detector gets all the light. Now one mirror moves back by a quarter of a wavelength. The light goes there and back, so its way is longer by half a wavelength. Crest meets trough, and the detector gets nothing. After another quarter it is bright again.

What counts is the difference between the two ways, the *path difference* $x$. For light with the wavelength $\lambda$ it is bright whenever $x$ is a whole number of wavelengths, and dark halfway between. So while the mirror glides, the detector writes a wave, one full swing for each $\lambda$ of path difference.

::: figure fig:fou-one-colour {fig=f5-07-one-colour-one-wave width=1}
Two lamps with one colour each. A wavelength of 10 µm gives one wave in the record, and one of 5 µm gives a wave that swings twice as often. Both are in the infrared, so the colours in the drawing are only names.
:::

Now you see what the instrument does. The swings of infrared light are far too fast for any detector, some $3 \times 10^{13}$ in a second. The moving mirror turns each colour into a slow wave in the record, and a pencil could draw it. The wave still knows its colour: it says how many wavelengths fit into one centimetre of path difference. This number is called the *wavenumber*. For 10 µm it is 1000 per centimetre, written \qty{1000}{cm^{-1}}.

In @sec:fou-multiply-and-add we asked for turns in the record. Here the question is "how many waves in one centimetre?", and the answer is the axis of a chemist's infrared spectrum. The one is the other, divided by the length of the record.

## Two colours, and a beat {#sec:fou-beat}

What if the lamp sends two colours that are near each other, 1000 and 1100 waves per centimetre? The detector adds the light of both. At $x = 0$ both are in step. A bit further on, the second wave is ahead by a tenth of a swing, then by two tenths. After five swings it is ahead by half a swing. One is up while the other is down, and the record is flat. After ten swings they are in step again.

::: figure fig:fou-two-colours {fig=f5-07-two-colours-beats width=1}
The record of two colours with 1000 and 1100 waves per centimetre. It dies away at a path difference of 0.005 cm, comes back at 0.01 cm, and this goes on for ever.
:::

This is a beat, as with two tones (@sec:wav-beats). The distance from one loud place to the next is one divided by the difference of the wavenumbers, here $1/100 = \qty{0.01}{cm}$. Two colours that differ by 1 per centimetre beat only once in a whole centimetre. Keep this in mind for @sec:fou-length.

## A burst in the middle {#sec:fou-burst}

A lamp in a spectrometer is a hot rod, and it glows in all colours of the infrared at the same time. Each colour makes its own wave. What does the sum look like?

At the path difference zero all of them are at their top, whatever their wavelength. They add up to a high burst. A few micrometres away the short waves have made half a swing and the long ones have hardly begun. Some are up and some are down, and the sum is small. The more colours take part, the faster the burst dies away.

::: figure fig:fou-burst {fig=f5-07-burst-in-the-middle width=1}
Seven waves of seven colours, drawn one above the other, and their sum. They agree only at zero.
:::

::: definition def:fou-interferogram (Interferogram) {lean="none: a definition, with nothing to prove"}
An **interferogram** is the record of the detector of an interferometer: the brightness for each path difference $x$ between the two beams. Without the steady part it is a sum of waves,
$$ y(x) = \sum_i h_i \cos(2\pi\,\tilde\nu_i\,x). $$ {#eq:fou-interferogram}
Each colour $i$ in the light has one wave, with its wavenumber $\tilde\nu_i$ and the height $h_i$. The largest path difference in the record is called $L$.
:::

::: figure fig:fou-walk {fig=f5-07-walk-the-mirror width=1 interactive=walk-the-mirror}
The record grows while the mirror walks. Here the lamp has many colours, and the mirror has gone 30 µm of path difference to each side. On the site you move the mirror yourself, for one, two and many colours.
:::

Where is a gas in all this? Suppose that carbon dioxide stands in the beam. It takes away light near 667 and near 2349 waves per centimetre. So these waves are missing from the sum, and a wave that is missing changes the ripples far from the middle. In @fig:fou-opening you see it: the small swings on both sides come from the two gaps. The burst tells you how bright the lamp is. The ripples tell you what is in the way.

A chemist does not want to see the lamp. So the instrument makes two records, one without the sample and one with it. The program turns both into spectra and divides the second by the first. What is left is the part of the light that the sample let through, at each wavenumber.

## Red light as a ruler {#sec:fou-ruler}

The program needs readings at equal steps of the path difference. A clock cannot give them, because no motor runs evenly enough. So a second light goes through the same two mirrors, the red light of a small laser with the wavelength 632.8 nm. It has one colour only, and its wave in the record is perfectly regular. Each time it passes through zero in the same direction, the instrument takes one reading of the infrared light [@wikipediaftir2026].

::: figure fig:fou-laser {fig=f5-07-laser-as-a-ruler width=1}
The wave of the red light gives the marks, and at each mark the infrared light is read. If the mirror goes slower for a while, the marks come later, and the steps of the path difference stay equal.
:::

The step is then one wavelength of the red light, 632.8 nm. Many instruments use both directions of the zero and read twice as often [@herres1984]. Since the ruler is made of light, the axis of the spectrum is exact to many decimals. This is called the advantage of Connes, after Janine Connes, who recorded the carbon dioxide on Venus in this way in 1966 [@wikipediaftir2026].

The red light of the laser stays inside the closed instrument. Leave the lid on: nobody looks into it.

The other gain is time. A prism shows one colour after the other, and the light of all the others is thrown away meanwhile. Here the detector gets all the colours at each moment. Peter Fellgett saw that this makes a spectrum less noisy, if the noise comes from the detector [@wikipediaftir2026].

::: misconception mis:fou-what-the-detector-saw (A spectrum is what the detector saw)
*The idea:* the instrument looks at one wavenumber after the other and writes down how much light there is. The curve on the screen is the measurement.

*What is true:* the detector saw the sum of all the colours, at one path difference after the other. The curve on the screen was computed from it. Somebody chose the length of the record, the step, the treatment of the ends and the size of the axis (@sec:fou-burst). That does not make the spectrum false. But two spectra of one sample can look different although nothing in the sample has changed, and then the choices are the first place to look. We know of no study that asked learners about this idea.
:::

::: figure fig:fou-check-record {fig=f5-07-check-record width=1}
For the check: three records on the left and three spectra on the right, in another order.
:::

::: check chk:a-mirror-that-moves
1. Which record in @fig:fou-check-record belongs to which spectrum? Give a reason for each.
2. The mirror moves by 1 mm. By how much does the path difference change? How many swings does light with 2000 waves per centimetre make in the record?
3. Two colours give a beat with 0.05 cm from one loud place to the next. By how much do their wavenumbers differ?
4. The motor of the mirror sticks for a tenth of a second. What does the laser do for the record?
:::

A real mirror cannot walk for ever, and a real record is no line but a row of points. What does the spectrum lose by that?
