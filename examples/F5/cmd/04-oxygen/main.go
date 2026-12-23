// Command 04-oxygen reads the yearly means of the oxygen in the air at Mauna Loa and writes them as a picture for a browser:
//
//	go run ./F5/cmd/04-oxygen ../data/P2/scripps-o2-mlo/extract/yearly.csv > oxygen.svg
package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/plot"
)

func main() {
	if len(os.Args) != 2 {
		fail(fmt.Errorf("name one file, the table with the years"))
	}
	file, err := os.Open(os.Args[1])
	if err != nil {
		fail(err)
	}
	years, oxygen, err := read(file)
	if err != nil {
		fail(err)
	}
	// region plot
	p := plot.Plot{
		X: years, Y: oxygen,
		XWords: "year", YWords: "change of O₂/N₂, in per meg",
		Left: 1990, Right: 2026, Bottom: -900, Top: 0,
	}
	// endregion
	if err := plot.Write(os.Stdout, p); err != nil {
		fail(err)
	}
}

func fail(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}

// region read
// read gives the first column, the year, and the fourth, the oxygen.
func read(r io.Reader) (years, oxygen []float64, err error) {
	lines := bufio.NewScanner(r)
	for n := 1; lines.Scan(); n++ {
		cells := strings.Split(lines.Text(), ",")
		if n == 1 {
			continue // the names of the columns
		}
		if len(cells) != 5 {
			return nil, nil, fmt.Errorf("line %d has %d cells, wanted 5", n, len(cells))
		}
		year, err1 := strconv.ParseFloat(cells[0], 64)
		value, err2 := strconv.ParseFloat(cells[3], 64)
		if err1 != nil || err2 != nil {
			return nil, nil, fmt.Errorf("line %d has no number in cell 1 or in cell 4", n)
		}
		years, oxygen = append(years, year), append(oxygen, value)
	}
	return years, oxygen, lines.Err()
}

// endregion
