// Look first: what one should know about a file with numbers before one uses it.
//
//	go run ./F5/cmd/03-look ../data/F5/frere-raw/raw/vo201.csv
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	if len(os.Args) != 2 {
		fmt.Println("write the path of one file behind the name of the program")
		os.Exit(2)
	}
	// region open
	path := os.Args[1]
	file, err := os.Open(path)
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
	all := []string{}
	lines := bufio.NewScanner(file)
	for lines.Scan() {
		all = append(all, lines.Text())
	}
	// endregion
	if lines.Err() != nil {
		fmt.Printf("after line %d: %v\n", len(all), lines.Err())
		os.Exit(1)
	}
	file.Close()

	between := commonSign(all)
	fmt.Printf("%d lines; the sign between the fields seems to be %q\n", len(all), between)
	for i, line := range all {
		if i < 10 || i >= len(all)-10 {
			fmt.Printf("%4d  %s\n", i+1, line)
		}
		if i == 10 && len(all) > 20 {
			fmt.Println("      ...")
		}
	}
	fmt.Println()
	for column := range widest(all, between) {
		extremes(all, between, column)
	}
}

// commonSign gives the sign that stands in most lines: a semicolon, a tab, a comma or a blank.
func commonSign(all []string) string {
	best, most := " ", 0
	for _, sign := range []string{";", "\t", ",", " "} {
		n := 0
		for _, line := range all {
			if strings.Contains(line, sign) {
				n++
			}
		}
		if n > most {
			best, most = sign, n
		}
	}
	return best
}

// fields cuts a line.
func fields(line, between string) []string {
	if between == " " {
		return strings.Fields(line)
	}
	return strings.Split(line, between)
}

// widest gives the largest number of fields in a line.
func widest(all []string, between string) int {
	most := 0
	for _, line := range all {
		most = max(most, len(fields(line, between)))
	}
	return most
}

// extremes prints the smallest and the largest number of a column, and what is no number.
func extremes(all []string, between string, column int) {
	begin := beginOfNumbers(all, between)
	// region extremes
	n, bad := 0, 0
	low, high, firstBad := "", "", ""
	smallest, largest := 0.0, 0.0
	for i, line := range all {
		row := fields(line, between)
		if i < begin || column >= len(row) {
			continue
		}
		x, err := strconv.ParseFloat(row[column], 64)
		where := fmt.Sprintf("%s in line %d", row[column], i+1)
		switch {
		case err != nil && bad == 0:
			bad, firstBad = 1, fmt.Sprintf("%q in line %d", row[column], i+1)
		case err != nil:
			bad++
		default:
			n++
			if n == 1 || x < smallest {
				smallest, low = x, where
			}
			if n == 1 || x > largest {
				largest, high = x, where
			}
		}
	}
	// endregion
	if n == 0 {
		fmt.Printf("column %d: no numbers\n", column+1)
		return
	}
	fmt.Printf("column %d: %d numbers, the smallest is %s, the largest %s\n", column+1, n, low, high)
	if bad > 0 {
		fmt.Printf("          fields that are no number: %d, the first is %s\n", bad, firstBad)
	}
}

// beginOfNumbers gives the place of the first line that has a number in its first two fields.
func beginOfNumbers(all []string, between string) int {
	for i, line := range all {
		row := fields(line, between)
		good := 0
		for _, field := range row {
			if _, err := strconv.ParseFloat(field, 64); err == nil {
				good++
			}
		}
		if good > 0 && good >= min(2, len(row)) {
			return i
		}
	}
	return len(all)
}
