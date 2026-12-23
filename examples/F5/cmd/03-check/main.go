// The short programs of the questions and the problems of Chapter 3, so that the outputs in the book come from a run.
//
//	go run ./F5/cmd/03-check
package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

func main() {
	fmt.Println("the files with a known fault")
	for _, name := range []string{"03-ten-lines.csv", "03-gap.csv", "03-comma.csv", "03-blanks.txt", "03-slipped.csv"} {
		file, err := os.Open("F5/data/" + name)
		if err != nil {
			fmt.Println(err)
			continue
		}
		t, err := table.Read(file)
		if err != nil {
			fmt.Println(name, "cannot be read:", err)
			continue
		}
		for _, column := range t.Names {
			mean, gaps := table.Mean(t.Columns[column])
			fmt.Printf("%s %s: %d rows, %d gaps, mean %.4f\n", name, column, len(t.Columns[column]), gaps, mean)
		}
	}

	fmt.Println("small tables")
	for _, text := range []string{
		"a;b\n1;2\n", "a;b\n1;2\n\n3;4\n", "a;b\n1;2;3\n", "a,b\n1,5,2,5\n", "0;1\n1;2\n", "a;a\n1;2\n", "a;\n1;2\n",
		"a;b\n1;2 mV\n", "a;b\n1;1.091.667\n", "a;b\n1;NaN\n", "a;b\n1;Inf\n", "a;b\n1;O.5\n", "", "a;b\n", "a b\n1 2\n", "a\tb\n1\t\n",
	} {
		t, err := table.Read(strings.NewReader(text))
		fmt.Printf("%q: %v %v\n", text, t.Columns, err)
	}

	fmt.Println("packed lines")
	for _, line := range []string{
		"A02K5J2%j1TL", "C0J1TkLl", "B5K4J1%j3TkN", " 12 15 -3", "+12+15-3", "A2A5c", "E2", "K5", "A0?", "A02K5J2%j1TL S", "@S5", "A5T",
	} {
		values, err := table.Unpack(line)
		fmt.Printf("%q: %v %v\n", line, values, err)
	}

	fmt.Println("what three readers make of a time")
	text := "1.091.667"
	x, err := strconv.ParseFloat(text, 64)
	fmt.Println(x, err)
	x, err = strconv.ParseFloat(strings.ReplaceAll(text, ".", ""), 64)
	fmt.Println(x, err)
	x, err = strconv.ParseFloat("1.091667", 64)
	fmt.Println(x, err, 60*x)

	fmt.Println("the problem with the largest number:")
	largestOf("-18.2\n-17.9\n-19.4\n")

	fmt.Println("a gap is not equal to itself:", math.NaN() == math.NaN(), math.NaN()+1)
}

func largestOf(text string) {
	// region largest
	lines := bufio.NewScanner(strings.NewReader(text))
	largest := 0.0
	for lines.Scan() {
		x, err := strconv.ParseFloat(lines.Text(), 64)
		if err == nil && x > largest {
			largest = x
		}
	}
	fmt.Println(largest)
	// endregion
}
