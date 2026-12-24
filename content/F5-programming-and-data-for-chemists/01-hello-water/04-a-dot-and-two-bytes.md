---
title: A dot and two bytes
---

Blue vitriol is copper sulfate with water in its crystal, $\ce{CuSO4.5H2O}$. There is a dot in the middle of the formula, and then a number that stands *before* something and not behind it. Our six rules know neither. The dot has a second surprise in it, and that one has nothing to do with chemistry.

## The number in front {#sec:hlo-number-in-front}

Let us see first what the formula counts. One unit of the crystal has one copper ion, one sulfate ion and five water molecules (@sec:sal-dot). The dot only keeps the two groups apart. It is no sign for times. You add the water to the salt.

::: figure fig:hlo-count-water {fig=f5-01-count-the-water width=1 interactive=count-the-water}
Blue vitriol in three views. The five water molecules stand behind the dot. On the site you add them one by one and see how the sum grows.
:::

And how far does the 5 reach? A number *behind* a symbol counts one symbol. A number *in front* counts the whole group up to the next dot or to the end. So $\ce{5H2O}$ is ten hydrogen and five oxygen atoms.

::: figure fig:hlo-two-fives {fig=f5-01-two-readings-of-the-five width=1}
Two readings of the 5. If it counted only the hydrogen, four oxygen atoms would be missing.
:::

In words the new rule is short. *Cut the formula at the dots. Read the number at the beginning of each part, or take 1 if there is none. Do the part with the pile, and add its list to the sum that many times.* In Go it needs one more round, and this round goes from dot to dot:

```go file=examples/F5/formula/formula.go region=parse
// Parse reads a formula and gives how many atoms of each element it has.
func Parse(text string) (map[string]int, error) {
    signs := []rune(text)
    if err := fault(signs); err != nil {
        return nil, err
    }
    total := map[string]int{}
    i := 0
    for i < len(signs) {
        n, start := number(signs, i) // the 5 of 5H2O, or 1
        atoms, next := group(signs, start)
        add(total, atoms, n)
        i = next + 1 // over the dot
    }
```

The listing stops where the check for too many atoms begins. The lines with `fault` and `err` look for a mistake in the formula before the reading starts. They belong to the next section, so take them for now as a guard at the door.

::: example ex:hlo-blue-vitriol (With the 5 and without it)
The salt without its water has $63.546 + 32.06 + 4 \times 15.999 = \qty{159.602}{g/mol}$. Five waters have $5 \times 18.015 = \qty{90.075}{g/mol}$. The sum is 249.677 g/mol, and this is what the program prints:

```text
CuSO4·5H2O 249.677 g/mol map[Cu:1 H:10 O:9 S:1]
```

A program that skips the 5 gets $159.602 + 18.015 = \qty{177.617}{g/mol}$. That is the right answer for another crystal, the one with a single water. So here a wrong program gives the right number of a real substance. It does not get worse than that.
:::

::: example ex:hlo-alum (Everything at once)
Alum is $\ce{KAl(SO4)2.12H2O}$. It has a bracket, a dot, a number with two digits and four elements before the water. By hand, the first part gives K 1, Al 1, S 2, O 8, and the second H 24, O 12. Together: K 1, Al 1, S 2, O 20, H 24. The mass is
$$ \qty{39.098}{} + \qty{26.982}{} + 2 \times \qty{32.06}{} + 20 \times \qty{15.999}{} + 24 \times \qty{1.008}{} = \qty{474.372}{g/mol}. $$
The program finds the same five numbers and the same mass. We could have made up a longer formula for the test. But this one stands on a real label, and it uses each rule at least once.
:::

## Ten characters, eleven bytes {#sec:hlo-bytes}

Count the characters of `CuSO4·5H2O`. There are ten. Now ask the computer how much room the text takes on the disk.

```go file=examples/F5/cmd/01-bytes/main.go region=bytes
text := "CuSO4·5H2O"
fmt.Println(len([]rune(text)), "characters")
fmt.Println(len(text), "bytes")
fmt.Println([]byte(text))
```

```text
$ go run ./F5/cmd/01-bytes
10 characters
11 bytes
[67 117 83 79 52 194 183 53 72 50 79]
```

A *byte* is a number from 0 to 255, and files and memory are made of bytes. The letters of English, the digits and some signs have small numbers in the long list, below 128, and each of them fits into one byte. The dot in the middle has the number 183. Yet there are two bytes for it, 194 and 183.

::: figure fig:hlo-dot-in-bytes {fig=f5-01-dot-in-bytes width=1}
The same text twice. Above, one box for each character. Below, one box for each byte. The dot takes two.
:::

Why two? There are far more than 256 characters in the world, so most of them need more than one byte. The way that nearly all texts use today is called UTF-8. An old English text stays as it was, with one byte for each letter. For everything else the first byte is 194 or higher, and it also says how many bytes belong together. Ken Thompson worked this out on one evening in September 1992, on a placemat in a diner in New Jersey, and Rob Pike sat with him [@wikipediautf82026]. Both of them were later among the three people who designed Go [@wikipediagolanguage2026].

So Go has two ways to look at one text. `len(text)` counts bytes. `len([]rune(text))` counts characters [@pike2013]. For `H2O` both give 3, and you can go on for years without noticing that there is a difference. Then one day a dot, a µ or a ° comes along.

::: pitfall pit:hlo-bytes-for-characters (A strange letter before the dot)
<!-- chb:allow S014 the strange letter is the subject of this pitfall -->
Take each byte of blue vitriol for a character, and print it. You get `CuSO4Â·5H2O`. An Â stands before the dot, and nobody typed it. It is the byte 194, read as if it were a character. You have probably seen such letters in an e-mail or in a table from a balance, as in "25 Â°C". Nothing is wrong with the file. It was written as UTF-8 and read byte by byte. Do not delete the strange letters by hand. Tell the program how to read the file.
:::

That is why `Parse` begins with `[]rune(text)`. After this line, place 5 is the dot and place 6 is the `5`, and no function has to think of bytes again.

## Signs that look alike {#sec:hlo-many-dots}

There is one more trap, and your eye cannot see it. The list of all characters has several dots, and in print some of them look the same.

::: figure fig:hlo-many-dots {fig=f5-01-many-dots width=1}
Six signs that people type between a salt and its water. To the program they are six different numbers. It reads the first two.
:::

Which of them should the program read? We decided on two: the middle dot, which is the right sign, and the star, because many keyboards have no dot. And the others? We could read them all as the same dot. For the bullet that would do no harm. But the full stop has another meaning in the neighbourhood of numbers: in `Fe0.95O` it is a decimal point. A program that is kind in one place may be wrong in another. So ours says what it found, and asks for one of the two signs that it knows.

You may decide in a different way. What counts is that you decide, write it down, and do not leave it to chance.

::: figure fig:hlo-check-bytes {fig=f5-01-check-bytes width=0.8}
For the check: four short texts.
:::

::: check chk:a-dot-and-two-bytes
1. How many characters and how many bytes has each text in @fig:hlo-check-bytes?
2. Washing soda is $\ce{Na2CO3.10H2O}$. How many hydrogen and how many oxygen atoms does the formula count?
3. A list has 200 formulas, and each has one dot. A program says that the list is 200 characters longer than you counted by hand. What did it count?
4. Why is a formula with small figures, such as `H₂O`, longer in bytes than `H2O`? (Each of the ten small figures needs three bytes.) How many bytes has it?
:::
