---
title: Your first hour
---

At the end of this hour a line of text stands on your screen, and you made it. Between now and then there are many small steps, and most of them have nothing to do with programs. Do them slowly. If you have a friend who has done it before, this is the hour to ask for company. Is the computer not yours? Then ask its owner first.

## One thing to install {#sec:f5-install}

You need the Go tools and nothing else. They are free. Type the address `go.dev/dl` into your browser yourself, and do not follow an advertisement that offers the same. Take the first file on that page for your kind of computer. In December 2026 the newest version was 1.27.5, and the programs of this book ran with 1.26.5. Any version from 1.26 on should do.

| Your computer | The file | What the page of Go says to do |
| :------------ | :--------------- | :------------------------------------------ |
| Windows 10 or later | ends with `.msi` | open it and follow the questions; then close every window for commands and open a new one |
| Mac, macOS 13 or later | ends with `.pkg` | open it and follow the questions; then open a new window for commands |
| Linux | ends with `.tar.gz` | follow the three lines on the page `go.dev/doc/install`; look twice at the one that deletes an old Go, for it asks nothing; the line with `PATH` may count only after you have signed in again |

These steps are from the page of the Go project [@goinstall2026]. A Mac has one of two kinds of processor, and the page offers a file for each. "About This Mac" in the menu with the apple says which one you have.

## A window that waits for a sentence {#sec:f5-window}

Now you need a window into which you type commands. On Windows open the Start menu, type `cmd` and press Enter. On a Mac click on the magnifying glass in the bar at the top, type `Terminal` and click on what it finds [@appleterminal2026]. On Linux it is called a terminal too.

The window shows a short text and a mark that blinks. It waits. Type this, and press Enter at the end:

```text
$ go version
```

The sign `$` is not typed. It stands in this book for "here you type". If the answer begins with `go version go1.`, the worst part of the hour is over. If the window says that it does not know the word `go`, close it, open a new one and try again. That helps often, because a window learns about new programs only when it opens. If it does not help, install Go once more, and read each question this time.

You will need four commands to find your way. A folder on the screen and a folder in this window are the same thing.

| You want to | Windows | Mac and Linux |
| :------------------------- | :-------------- | :-------------- |
| see where you are | `cd` | `pwd` |
| see what is in here | `dir` | `ls` |
| make a new folder | `mkdir water` | `mkdir water` |
| go into it, and out again | `cd water`, `cd ..` | `cd water`, `cd ..` |

## Nine lines, typed by you {#sec:f5-eight-lines}

Make a folder and go into it. Then tell Go that a program shall live here:

```text
$ mkdir water
$ cd water
$ go mod init water
go: creating new go.mod: module water
```

Open a program that writes plain text. The simple editor of your computer is good enough, but a program for letters, with fonts and margins, is not. On a Mac the simple editor is TextEdit, and it begins with a text for letters. So choose "Make Plain Text" in its menu "Format" before you type [@appletextedit2026]. Then look at your first quotation mark. If it is curved, Go will not take it (message 7 below). Type this:

```go file=examples/F5/cmd/00-water/main.go region=whole
package main

import "fmt"

func main() {
    name := "H2O"
    mass := 2*1.008 + 15.999
    fmt.Println(name, mass, "g/mol")
}
```

Save it in the folder `water` under the name `main.go`. Then look with `dir` or `ls`. Is the name there `main.go.txt`? Then the editor has added an ending that you did not ask for, and you give the file its right name.

What will the program say? Write it down first. Then type:

```text
$ go run .
H2O 18.015 g/mol
```

The dot means "the program in this folder". The first run may take a while, for Go first builds the parts that it needs. The later ones are quick.

That was a program. You wrote it, and a machine did what you wrote. Look at it for a moment. Then break it.

## Eight messages that you will meet {#sec:f5-eight-messages}

Break your program eight times, one break at a time, and mend it after each. Before each run say aloud what the message will be. @fig:f5-eight-messages has the breaks and the messages. Four of them need something that your nine lines do not have. Here is what you type for them:

| Message | Type this |
| :------ | :------------------------------------------------ |
| 2 | a new line above the one with `mass`: `carbon := 12.011` |
| 3 | a new line under `import "fmt"`: `import "math"` |
| 5 | two new lines above the one with `mass`: `atoms := 2` and `hydrogen := 1.008`; then change that line to `mass := atoms*hydrogen + 15.999` |
| 6 | a new line under the one with `name`: `name := "water"` |

For message 4 take away the round bracket at the end of the line with `Println`, and not the one in the last line. For message 8 type `cd ..` before you run it. Read the front of a message, too. It begins with the file, the line and the place in the line: `./main.go:8:23` is line 8, character 23. Look there first, and then one line higher, because a bracket that is missing is often noticed one line too late.

::: figure fig:f5-eight-messages {fig=f5-00-eight-messages width=1}
Eight messages of Go 1.26.5, each from a small program that we broke in this way, without the place in front. What it means is in your words and not in the words of the machine.
:::

Sometimes there are five messages at once. Take the first, mend it and run again. The other four may be gone, because they came from the same slip.

And if the message is one that you have never seen? Then copy it without the name of your file, and look for it on the internet. Somebody has had it before you.

## The programs of this book {#sec:f5-get-the-programs}

You can stop here for today. For Chapter 1 you need nothing more than your folder. The larger programs come with the repository of the book, `github.com/tamnd/chemistry3-handbook`, and there are two ways to them.

- **With the browser.** Above the list of files is a button "Code", and in it "Download ZIP" [@githubzip2026]. It is the whole library with all its pictures: 376 MB in December 2026, and more than 1 GB when it is unpacked. Do this at a good connection. You need only the two folders `examples` and `data`.
- **With git,** if you have it, only the two folders come, and that is about 25 MB:

```text
$ git clone --depth 1 --filter=blob:none --sparse https://github.com/tamnd/chemistry3-handbook.git
$ cd chemistry3-handbook
$ git sparse-checkout set examples data
```

Then go into the folder `examples` and start the first program of the book. It says the same as yours.

```text
$ go run ./F5/cmd/01-water
H2O 18.015 g/mol
```

Nothing else has to be loaded, now or later, for the programs use only what comes with Go.

## What we have not tried {#sec:f5-not-tried}

The programs and the messages of this page are from a computer with Linux. The steps for Windows and for the Mac are from the pages of those who make the tools, read on 24 December 2026, and nobody has done them for this book. If a step is wrong on your computer, it is not you. Please tell us, for this is the page on which most people give up.
