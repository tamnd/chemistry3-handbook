---
title: Colours for all eyes
---

You drew three curves in dark red, dark green and blue. On your screen they are as different as three things can be. Then somebody prints the page on an old machine without colour. Somebody else looks at your screen, and has never seen red as you see it. What is left of your plot?

## The colour that is left {#sec:plt-lightness}

@fig:plt-grey shows six colours, and below each what a printer without colour makes of it.

::: figure fig:plt-grey {fig=f5-04-colours-in-grey width=1}
Six colours, and the grey that is as light as each of them. The number is the lightness.
:::

Yellow is nearly gone. Dark green, dark red and blue have become the same grey, or so close to it that you must look twice. The *name* of a colour is lost in print. What remains is how light it is.

::: definition def:plt-lightness (Lightness) {lean="none: a definition, with nothing to prove"}
The **lightness** of a colour is a number that says how light it looks beside white. White paper has 100 and black has 0. Equal steps of the number are meant to look like equal steps.
:::

How do you get this number? A colour on a screen is made of three lamps, red, green and blue. Each gets a number from 0 to 255. The number is no amount of light, however. It climbs on a bent scale, so that the steps suit the eye. The rule therefore has three steps.

1. Turn each of the three numbers into its share of the full light.
2. Add the shares with the weights 0.2126 for red, 0.7152 for green and 0.0722 for blue [@wikipediasrgb2026]. Green counts most, because our eyes are most sensitive there, and blue counts least.
3. Take the third root of this sum, times 116, minus 16 [@wikipediacielab2026]. Near black a straight line takes the place of the root.

::: example ex:plt-lightness (Red and green, full and dark)
*Full red* has the numbers 255, 0, 0. The share of the red lamp is 1, and the sum is 0.2126. The third root is 0.597, and $116 \times 0.597 - 16 = 53$.

*Full green* has 0, 255, 0, and the sum is 0.7152. The third root is 0.894, and we get 88. So full green is far lighter than full red. In grey you could tell them apart.

*Dark red*, 192, 0, 0, has a share of 0.527, and the sum is $0.2126 \times 0.527 = 0.112$. This gives 40.

*Dark green*, 0, 128, 0, has a share of 0.216, and the sum is $0.7152 \times 0.216 = 0.154$. This gives 46.

The two dark ones are chosen for many plots, because they look calm. They are only 6 apart.
:::

In Go these are the three steps. The function `linear` does the first one, and `math.Cbrt` is the third root.

```go file=examples/F5/plot/grey.go region=lightness
// Lightness says how light a colour of a screen looks, from 0 for black to
// 100 for white. Red, green and blue go from 0 to 255.
func Lightness(red, green, blue float64) float64 {
    light := 0.2126*linear(red) + 0.7152*linear(green) + 0.0722*linear(blue)
    if light < 0.008856 {
        return 903.3 * light
    }
    return 116*math.Cbrt(light) - 16
}

// linear gives the share of the full light that a number from 0 to 255 stands for.
func linear(number float64) float64 {
    v := number / 255
    if v <= 0.04045 {
        return v / 12.92
    }
    return math.Pow((v+0.055)/1.055, 2.4)
}
```

`go run ./F5/cmd/04-grey` prints a small table of six colours:

```text
full red    53
full green  88
dark red    40
dark green  46
yellow      97
paper      100
```

Look at the last two lines. Yellow is 97 and the paper is 100. A yellow line on white paper is a line for bright rooms and young eyes, if at all. On a black screen the same yellow is one of the best colours that you can choose. So lightness is always a question of two: the line and what lies behind it.

## The rainbow draws edges {#sec:plt-rainbow}

Colours often stand for numbers, for example on a map of temperatures, or in a picture of a spectrum that changes with time. Many programs offered a rainbow for this, from blue over green and yellow to red. It looks rich. What does it do to the numbers?

::: figure fig:plt-rainbow {fig=f5-04-rainbow-lies width=1}
One smooth hill, seen from above in two sets of colours, each with its copy in grey. The hill has one top and no edge.
:::

Follow the grey copy of the rainbow in @fig:plt-rainbow from the left to the middle. It gets lighter, and then darker again. The lightest place is at yellow, and yellow stands neither at the top nor at the foot of the hill. So the eye sees a bright band on each side and a dark hole in the middle, where there is one smooth hill. In colour it finds edges where the colours change fast, and a broad flat field in the green. The data have none of this. Three researchers write that a rainbow can bend what you see by more than 7 percent of the whole range of the data [@crameri2020].

The lower pair begins dark and gets lighter in even steps. Its grey copy still has one hill, and nobody has to ask which colour means "more".

The rule is short: if colours stand for numbers with an order, let the lightness climb with the number, in even steps. If there is a middle that matters, for example the freezing point on a map, let the lightness fall from it to both sides.

## Other eyes {#sec:plt-other-eyes}

The eye has three kinds of cells for colours, the *cones*. In some people one kind is missing or works differently, and then certain colours look alike. About 8 of 100 men and 1 of 200 women have eyes of this kind [@crameri2020]. In a lecture with fifty men you can expect four.

::: figure fig:plt-eyes {fig=f5-04-eyes-of-others width=1 interactive=eyes-of-others}
Three curves in dark red, dark green and blue, as the usual eye sees them, as an eye without the green cone would see them, and in grey. On the site you choose the eye, and you change to black, orange and blue. The colours are computed with a published model [@machado2009].
:::

In the middle picture of @fig:plt-eyes red and green have become the same brown. Somebody with such eyes hears "the red curve is above the green one" and has nothing to look at.

::: misconception mis:plt-same-eyes (All eyes see the same colours)
*The idea:* I can see that the curves are red and green. So everybody can.

*What is true:* one man in twelve or thereabouts cannot rely on it. Often he will not say so, for he has seen plots like this all his life. The cure is no special plot for a few people. A pair of colours that also differ in lightness (@sec:plt-other-eyes) is good for all: for other eyes, for the old printer, for the bad lamp in the lecture hall.
:::

The picture is a computation, and nobody with other eyes has looked at our figure for us. If you know somebody with such eyes, show it to him or her, and ask.

## More than a colour {#sec:plt-patterns}

There is a safer way than choosing better colours: say each thing twice.

::: figure fig:plt-patterns {fig=f5-04-letters-and-patterns width=1}
The dye at three distances from the lamp, computed. On the left only the colour says which curve is which, and you must go to the key and back. On the right each curve has its name at its end and a pattern of its own.
:::

On the right of @fig:plt-patterns you could take all the colour away, and nothing would be lost. The distance stands at the end of each curve, so that the eye does not have to travel to a key. The patterns are full, dashed and dotted, and the colours differ in lightness, too. Any one of the three would do. Together they survive a copy of a copy.

You need no program to test a plot for this. Print it in grey, or let your telephone take a picture without colour, and give it to a friend with the question: "Which curve is which?"

::: figure fig:plt-check-grey {fig=f5-04-check-grey width=1}
For the check: four pairs of colours.
:::

::: check chk:colours-for-all-eyes
1. Which pair in @fig:plt-check-grey disappears in grey? Use the numbers of @fig:plt-grey.
2. A plot has a yellow curve on white paper. A friend prints it larger. Does this help? What would?
3. A map shows the acidity of a lake in rainbow colours, and there is a sharp yellow ring in it. What do you ask before you sail there?
4. You may use only one colour for a plot with three curves. How do you keep them apart?
:::
