---
title: From a number to a place
---

A screen and a sheet of paper know nothing about seconds. They know places. A screen counts its places in *pixels*, small squares in lines and columns. So the first question of every plot is: at which pixel do 24 seconds stand?

## Share of the way {#sec:plt-share}

You can answer it with two rulers. Lay a ruler with seconds, from 0 to 60, above a ruler with pixels, from 60 to 460, so that both ends agree (@fig:plt-rulers). Go down from 24 s, and read.

::: figure fig:plt-rulers {fig=f5-04-number-to-pixel width=1}
Two rulers with the same ends. A number has gone the same share of the way on both.
:::

What stays the same on both rulers is the *share* of the way. 24 s is 0.4 of the way from 0 to 60. So the place is 0.4 of the way from pixel 60 to pixel 460, and this is pixel 220. That is the whole secret of a plot, and it can be written in one line.

::: derivation der:plt-scale (The rule from a number to a place) {lean="none: a straight line through two points, two lines of school algebra"}
An axis goes from the number $\text{lo}$ to the number $\text{hi}$. On the page it goes from the place $a$ to the place $b$. Where does the number $v$ stand?

1. The share of the way that $v$ has gone is $(v - \text{lo})/(\text{hi} - \text{lo})$. It is 0 at $\text{lo}$ and 1 at $\text{hi}$.
2. The place $p$ has gone the same share of the way from $a$ to $b$:
$$ p = a + \frac{v - \text{lo}}{\text{hi} - \text{lo}}\,(b - a). $$ {#eq:plt-scale}
3. To go back, solve for $v$. The letters change places in pairs:
$$ v = \text{lo} + \frac{p - a}{b - a}\,(\text{hi} - \text{lo}). $$ {#eq:plt-back}
:::

Such a rule is called a [scale]{.idx}. Step 3 says that the way back is a scale as well, from $[a, b]$ to $[\text{lo}, \text{hi}]$. You need it when a plot is all you have. Somebody printed it thirty years ago, the table is lost, and you want the numbers.

Notice what the rule does not ask. Nothing in it says that $b$ must be larger than $a$. This helps us at once.

::: example ex:plt-pixel (One reading, two pixels)
After 24 s in the light the absorbance of the dye is 0.150. The axis of time goes from 0 to 60 s, between the pixels 60 and 460. The axis of the absorbance goes from 0 to 0.25. It is 300 pixels high, and 20 pixels are left free above it.

*Along x:* $60 + \dfrac{24}{60} \times 400 = 220$.

*Along y:* a screen counts its lines from the top. So the upper end, 0.25, is at pixel 20, and the lower end, 0, is at pixel 320. We take $a = 320$ and $b = 20$. Then $320 + \dfrac{0.150}{0.25} \times (20 - 320) = 320 - 180 = 140$.

The reading becomes a point 220 pixels from the left and 140 pixels from the top.
:::

::: figure fig:plt-down {fig=f5-04-down-is-more width=1}
The numbers grow upwards and the pixels grow downwards. A scale with $a > b$ takes care of it.
:::

Forget this turn, and your plot stands on its head. The dye would seem to get bluer in the light. The program would not complain, because each number is where the rule put it.

## The rule in Go {#sec:plt-scale-go}

For one plot we need two scales, one for each axis, and each will be used for all points. It would be tedious to write down the four ends each time. Can we give the ends once and get back something that knows them? In Go we can. A function may give back a number, a text or a list, and it may also give back *another function*. You say so where the kind of the result stands: `func(float64) float64` is the kind "a function that takes a number and gives a number".

```go file=examples/F5/plot/scale.go region=scale
// Scale gives the rule that puts lo at a and hi at b, on a straight line.
func Scale(lo, hi, a, b float64) func(float64) float64 {
    return func(v float64) float64 {
        return a + (v-lo)/(hi-lo)*(b-a)
    }
}
```

Read it from the outside. `Scale` takes the four ends. What it returns is a new function without a name, and the line in the middle is @eq:plt-scale. That inner function still knows `lo`, `hi`, `a` and `b` after `Scale` has finished. It took the boxes along [@gospec2026]. The whole program is in the folder `examples/F5/plot` of the repository of this book.

Now we make two scales and use them:

```go file=examples/F5/cmd/04-scale/main.go region=use
x := plot.Scale(0, 60, 60, 460)
y := plot.Scale(0, 0.25, 320, 20)
fmt.Println(x(24), y(0.15))
```

```text
220 140
```

`x` is a box like any other, but what lies in it is a rule. So you may write `x(24)`. The two numbers are those that we found with the pencil.

The way back needs no new function, only the ends in the other order:

```go file=examples/F5/cmd/04-scale/main.go region=back
second := plot.Scale(60, 460, 0, 60)
fmt.Println(second(220), second(x(24)))
```

```text
24 24
```

There and back again gives the number that we began with. You know this kind of test from Chapter 2: something must stay the same.

What breaks it? Let `lo` and `hi` be equal, for example when all readings are the same. Then the share is something divided by 0. Go makes no fuss about it and hands you `NaN` or an infinite number. So whoever calls `Scale` must look at the ends first. Our program will do it below.

## A plot in text {#sec:plt-text}

You can draw with this rule at once, without any program for pictures. Turn the page by a quarter, so that the time runs down, and let the characters of a line be the pixels. Here the twelve readings of the dye are in two lists, `seconds` and `readings`.

```go file=examples/F5/cmd/04-fading/main.go region=text
func text() {
    column := plot.Scale(0, 0.25, 0, 50)
    for i, t := range seconds {
        fmt.Printf("%2.0f s |", t)
        place := int(math.Round(column(readings[i])))
        for k := 0; k < place; k++ {
            fmt.Print(" ")
        }
        fmt.Println("*")
    }
}
```

The scale runs from column 0 to column 50. `math.Round` goes to the nearest whole number, because there is no half of a column. Then the inner round prints as many spaces as needed, and a star. This is what comes out:

::: figure fig:plt-in-text {fig=f5-04-plot-in-text width=1}
The output of `go run ./F5/cmd/04-fading`. Twelve lines of text, and you see that the readings fall, and that they fall more slowly at the end.
:::

This is not a toy. It runs on every machine, also on one that you reach only through a line of text. A plot like this in the first minute has saved many an afternoon. Look at the readings before you compute with them.

## A picture is a text, too {#sec:plt-picture}

Can a program that writes only text make a real picture? Yes, because there is a language for pictures that is itself a text. It is called *SVG*, and every browser can read it. A point is one line of it:

```text
<circle cx="220.0" cy="140.0" r="4"/>
```

This says: a disc, its centre 220 pixels from the left and 140 from the top, with a radius of 4. The numbers `cx` and `cy` are what our two scales give. So all that is left to do is to write such lines in a good order.

First we say what a plot *is* for our program. It is a box with parts, a `struct`, as in Chapter 2:

```go file=examples/F5/plot/write.go region=plot
// Plot is a set of points, the words at its axes, and the window through
// which you see them.
type Plot struct {
    X, Y           []float64
    XWords, YWords string  // the quantity and its unit
    Left, Right    float64 // the window along x
    Bottom, Top    float64 // the window along y
}
```

The [window]{.idx} is the piece of the numbers that you see. The words at the axes are a part of the box from the beginning, because a point without words means nothing.

The next question is where the text shall go: to the screen, into a file, or into a test that reads it? We do not want to decide this inside the function. Go has a kind for "something that takes what is written", and its name is `io.Writer`. The screen is one, and a file is one. The function `fmt.Fprintf` works like `fmt.Printf`, but it takes such a *writer* as its first argument:

```text
fmt.Fprintf(w, "%.1f mg\n", mass)
```

So the function that draws gets a writer `w` and a plot `p`.

```go file=examples/F5/plot/write.go region=write
// Write sends the plot to w, as a text that a browser shows as a picture.
func Write(w io.Writer, p Plot) error {
    if err := p.fault(); err != nil {
        return err
    }
    x := Scale(p.Left, p.Right, 60, 460)
    y := Scale(p.Bottom, p.Top, 320, 20)
    text := head + paper + frame
    xticks, yticks := Ticks(p.Left, p.Right, 8), Ticks(p.Bottom, p.Top, 8)
    for _, v := range xticks {
        text = text + fmt.Sprintf(below, x(v), x(v), decimals(xticks), v)
    }
    for _, v := range yticks {
        text = text + fmt.Sprintf(side, y(v), y(v)+5, decimals(yticks), v)
    }
    text = text + fmt.Sprintf(names, safe(p.XWords), safe(p.YWords))
    for i := range p.X {
        text = text + fmt.Sprintf(point, x(p.X[i]), y(p.Y[i]))
    }
    _, err := fmt.Fprintf(w, "%s</svg>\n", text)
    return err
}
```

It looks long, but it goes through the plot in the order in which you would draw it by hand: the sheet, the ticks below, the ticks at the side, the words, the points. The names `head`, `below`, `point` and so on are fixed pieces of SVG with holes for the numbers. `point`, for example, is the line with the circle. The function `Ticks` is the subject of the next section. At the end the whole text goes to the writer in one piece.

You run it with one line. The sign `>` puts what the program writes into a file, and you open the file with a browser:

```text
$ go run ./F5/cmd/04-fading picture > dye.svg
```

The file has 31 lines. The last three points and the end look like this:

```text
<circle cx="393.3" cy="201.2" r="4"/>
<circle cx="426.7" cy="213.2" r="4"/>
<circle cx="460.0" cy="219.2" r="4"/>
</svg>
```

Before anything is drawn, the method `fault` looks at the plot. It wants a y for each x, words at both axes, a window that is not empty, and all points inside the window. Leave out the words, and there will be no picture:

```text
an axis has no words: name the quantity and its unit
```

And a point outside the window is not dropped in silence. Make the window end at 50 s, and the program says `point 11, x = 55 and y = 0.089, lies outside the window`. Many programs leave such a point out and say nothing. We come back to this in the lab, where fourteen years are missing.

## The window is a choice {#sec:plt-window}

The program did not choose the window. You did, and it makes a difference.

::: figure fig:plt-window {fig=f5-04-stretch-the-window width=1 interactive=stretch-the-window}
The dye from 5 s to 60 s, in a window from 0 to 0.25. The curve falls through 48 percent of the height. On the site you move the two ends of the axis, and the same curve turns flat or steep.
:::

The absorbance falls by 59 percent between 5 s and 60 s. That is a property of the dye and the lamp. How far the curve falls *on the paper* is a property of the window. From 0 to 1 the curve uses 12 percent of the height, and the dye seems to be patient. From 0.08 to 0.25 it uses 71 percent, and the dye seems to die before your eyes. The words "a steep fall" in a report are therefore words about the window. Say "it falls by 59 percent in 55 seconds".

The shape of the frame does the same (@fig:plt-shapes). The best shape is the one in which the eye can see what there is to see: is the line straight, does it bend, is there a step? In a frame that is too low a bend is lost, because all pieces are nearly flat. In one that is too narrow it is lost again, because all pieces are nearly upright. The bend shows best when the line climbs or falls at about 45 degrees. You can check this with a calculator. Make a line one tenth steeper. At 45 degrees it turns by 2.7 degrees. A flat line at 6 degrees and a steep one at 84 degrees turn by only half a degree or so.

::: figure fig:plt-shapes {fig=f5-04-bank-to-45 width=1}
The oxygen in the air at Mauna Loa, 1991 to 2025, in three frames [@scripps2026]. In the middle one you can see that the fall got a little faster after the first years.
:::

::: figure fig:plt-check-pixel {fig=f5-04-check-pixel width=1}
For the check: one point, and the ends of both axes in numbers and in pixels.
:::

::: check chk:from-a-number-to-a-place
1. Which time and which concentration does the point in @fig:plt-check-pixel stand for?
2. A friend writes `y := plot.Scale(0, 0.25, 20, 320)`. What will the plot of the fading dye look like?
3. In our picture 60 s take 400 pixels, and 0.25 takes 300 pixels. How much time and how much absorbance is one pixel? Can the picture show the difference between 0.1500 and 0.1503?
4. A report says: "The curve on page 3 is much steeper than the one on page 7, so the first reaction is faster." What do you look at first?
:::
