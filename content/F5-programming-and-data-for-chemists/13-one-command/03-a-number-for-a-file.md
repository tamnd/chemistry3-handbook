---
title: A number for a file
---

Somebody sends you a file with 405 readings. You already have such a file. Same name, same size, nearly the same date. Is it the same one? You could print both and lay a ruler under each line. With 405 lines you would be done after tea. With the 136 megabytes of the archive you would never be done.

## One character, all signs {#sec:onc-one-character}

Here is what a program does. It reads the file from the first character to the last. For each piece it stirs all that it has read so far into a small pot of numbers, by a fixed recipe of sums and swaps. When the file is at its end, it writes down what is in the pot. The recipe that we use is called SHA-256. It was published in 2001, it is a standard of the USA [@wikipediasha2026], and it always gives 64 signs, each of them a digit or a letter from `a` to `f`. The standard says what it is for: to find out whether a message was changed [@fips180].

::: definition def:onc-checksum (Checksum) {lean="none: a definition, with nothing to prove"}
A **checksum** of a file is a short row of signs, computed from all characters of the file by a fixed rule. The same file always gives the same checksum. With a good rule, two different files never have the same one in practice.
:::

What does it look like when two files are nearly the same? Take the smallest file that a chemist can write.

::: example ex:onc-one-character (Water, a typing mistake, and a line end)
The first text is `H2O`. The second has a zero for the letter O, a mistake that you met in Chapter 1. The third is `H2O` again, but somebody pressed the return key after it.

```text
$ go run ./F5/cmd/13-sums
"H2O"   04efabdc792a2658f89e4046af87f4cefeb5b6657dba8fecbc1fdc9c88125efd
"H20"   fecf15500e395a983126227d1aec183a70a4fda9b3e3d2168b099902d4b56eb6
"H2O\n" a35f9603601b414e85e3eab9e75154f2a547dc17adc1bd0efe065287d437b652
```

Three characters or four, and always 64 signs. Is the second line a little like the first, because the texts are? Look for it. There is no likeness at all.
:::

::: figure fig:onc-one-character {fig=f5-13-one-character-all-signs width=1}
Two texts that a tired eye takes for the same, and their checksums. The signs that are equal at the same place are marked.
:::

Now your guess from the start of the chapter. In the file of the readings, line 179 says `403,48.0,0.2387`. Make it 0.2388. One character of 6496 is another one now. The two checksums begin with 681c1c51 and 16d54e10, and 61 of the 64 signs are different. Nearly all.

Why not all 64? Because three of them came out equal by chance. There are 16 signs, so a new sign is equal to the old one in one case out of 16. Of 64 signs, about 60 should change. We made 928 different changes of one character in this file and counted: 60.0 signs in the mean. The pot was stirred so well that a changed file has nothing in common with the old one but luck.

::: figure fig:onc-change-a-letter {fig=f5-13-change-a-letter width=1 interactive=change-a-letter}
One line of the readings, one changed digit, and the 64 signs before and after. On the site you change the digits yourself.
:::

This is why the program does not say *where* the files differ. It only says that they do. For the place you compare the two files line by line, as `git diff` does. And now you also know what the names of the steps in @sec:onc-beads are. Git computes a checksum over the whole folder, the sentence and the day, with an older rule of 40 signs, and it prints the first seven. If anybody changes a letter in an old step, the name of this step and of all later ones would change.

## What it can say and what not {#sec:onc-can-say}

Two sentences are enough, and they are not equally strong.

- *The checksums differ, so the files differ.* This is certain, because the rule has no chance in it.
- *The checksums are the same, so the files are the same.* This is not a proof. There are more files than checksums, so somewhere two files must share one. But with 64 signs you would have to try so many files that no one has ever seen it happen by accident. How many, you compute in @exr:onc-too-short.

And there is a third sentence that people like to add, and it is wrong: "The checksum is right, so the data are right." The checksum of a wrong number is as good as the checksum of a right one. It says that nothing has changed since somebody computed it, and no more.

In Go one line does the work, and it comes from the package `crypto/sha256`.

```go file=examples/F5/rebuild/sum.go region=sum
// Sum gives the checksum of a file as 64 signs.
func Sum(name string) (string, error) {
    body, err := os.ReadFile(name)
    if err != nil {
        return "", err
    }
    return fmt.Sprintf("%x", sha256.Sum256(body)), nil
}
```

`os.ReadFile` brings the whole file into the memory. `Sum256` stirs and gives back 32 numbers from 0 to 255. The form `%x` writes each of them with two signs, and so we have 64. No Go at hand? Your computer has a command for it already: `shasum -a 256` on a Mac, `sha256sum` on Linux, and `certutil -hashfile` with the word `SHA256` on Windows. All of them must print the same signs. That is the whole point of a fixed rule.

## A list beside the data {#sec:onc-list}

So each folder of data gets one file more. It has a line for each file, with its checksum and its name.

::: figure fig:onc-list {fig=f5-13-list-of-checksums width=1}
The list of what our program makes, with the first eight of the 64 signs. If one of the files changes, its line does not fit any more.
:::

Our program looks at such a list twice. Before it begins, it asks if the readings are the ones that we had. At the end it asks if its own results are the ones that are printed in this book. Both questions go to the same function.

```go file=examples/F5/rebuild/sum.go region=compare
// Compare looks whether these files of a folder have the checksums of a list.
func Compare(folder, list string, names ...string) error {
    lines, err := os.ReadFile(list)
    if err != nil {
        return err
    }
    for _, name := range names {
        sum, err := Sum(folder + "/" + name)
        if err != nil {
            return err
        }
        if !strings.Contains(string(lines), sum+"  "+name+"\n") {
            return fmt.Errorf("%s/%s: its checksum begins with %s, and this is not in %s; "+
                "is it another version?", folder, name, sum[:8], list)
        }
    }
    return nil
}
```

The three dots mean that you can give as many names as you like. For each name the function computes the checksum and looks for the line in the list. The message says what was read, where, and what was expected, as in @alg:hlo-error. The guess at the end is a question.

Copy the readings, change the one digit in run 403, and start the program with your copy.

```text
$ go run ./F5/cmd/13-rebuild -data bad
bad/extract/readings.csv: its checksum begins with 16d54e10, and this is not in bad/SHA256SUMS; is it another version?
```

It stops before it draws one point. Without the list it would have run to the end. The constants would have been the same in all printed digits, because one reading of 405 moves them by less than that. Nobody would have noticed, and the paper would have been made from data that nobody measured.

## What else must stay fixed {#sec:onc-fixed}

The data are fixed now. But the same data can still give another result tomorrow. @fig:onc-fixed has the six things that you must hold.

::: figure fig:onc-fixed {fig=f5-13-what-must-be-fixed width=1}
Six things that decide a printed number. If all six are the same, the file is the same, letter by letter.
:::

1. *The data.* The checksum looks after them.
2. *The program.* The history of @sec:onc-beads knows which step it was.
3. *The versions.* Your program calls other programs, and they change too. In our folder the file `go.mod` says which version of Go it was written for, and we use nothing but what comes with Go. If you use ten packages of other people, write down ten versions.
4. *The seed.* Without a fixed seed, 300 bags are another 300 bags each time (@sec:cur-a-die). Then also a perfect program gives another ±.
5. *The order.* You know the story of the files that came in another order on another computer (@sec:tst-files). Sort them. And never let a result depend on the order of a map.
6. *The digits.* This one needs an example.

::: example ex:onc-digits (One sum in two orders)
A molecule of glucose has 6 C, 12 H and 6 O. One program adds first all the carbon, then all the hydrogen, then all the oxygen. Another one goes along the molecule and adds C, H, H, O, six times. On paper both get 180.156. The two programs print this:

```text
180.15599999999992   180.156
```

They differ by 8 in the fourteenth place after the point. Each addition is rounded a little (@def:tst-rounding-error), and in another order the small losses are others. As chemistry this is nothing. For a checksum it is another file: one begins with 601cdc5e and the other with 88be75c8.

Now print both with three digits after the point. Both say 180.156, and both have the checksum 88be75c8.
:::

::: figure fig:onc-digits {fig=f5-13-last-digit-differs width=1}
The same sum in two orders. The table with all digits is another file on each computer. The table with the digits that mean something is the same file.
:::

You need no second program to meet this. Two computers can differ in the last digit with the same program, because a processor may do a multiplication and an addition in one step and round only once. The rules of Go allow it [@gospec2026]. So print the digits that mean something, and no more. You know this rule from F1, where it was about being honest (@def:rep-significant-digits). Here it does one thing more: the honest table is the one that stays the same.

Is it safe then? Nearly. If a value lies exactly at the edge between two last digits, the smallest difference can still turn 0.25 into 0.2 on one computer and into 0.3 on the other. We looked for this in our own five files, and @sec:onc-other-machine says how.

::: figure fig:onc-check-same-file {fig=f5-13-check-same-file width=1}
For the check: four pairs of files with the first signs of their checksums. They are invented.
:::

::: check chk:a-number-for-a-file
1. Look at @fig:onc-check-same-file. In which pairs are the files the same, in which are they different, and in which can you not say it?
2. A table was opened in a spreadsheet and saved again without any change. The checksum is another one. Name two reasons.
3. Somebody says: "I send the file and its checksum in the same mail, so nobody can have changed it on the way." What is wrong with this?
4. Why does our program compare the readings *before* it begins, and not only the results at the end?
:::

You can name a file, a folder and a day. Everything is fixed that can be fixed. Then the last piece is short: one line that you type.
