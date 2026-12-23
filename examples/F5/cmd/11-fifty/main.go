// The data lab: fifty lines, with the formula of the program beside the formula of the record.
//
//	go run ./F5/cmd/11-fifty
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
	"github.com/tamnd/chemistry3-handbook/examples/F5/graph"
)

func main() {
	file, err := os.Open("F5/data/11-fifty-lines.txt")
	if err != nil {
		fmt.Println("the file does not open; run this from the folder examples:", err)
		os.Exit(1)
	}
	defer file.Close()
	lines := bufio.NewScanner(file)
	for lines.Scan() {
		fields := strings.Fields(lines.Text())
		if len(fields) != 3 || fields[0] == "#" {
			continue
		}
		one(fields[0], fields[1], fields[2])
	}
}

// region one
// one prints a row: the formula of the record, our formula, the rings and the mass.
func one(name, record, line string) {
	m, err := graph.Read(line)
	if err != nil {
		fmt.Println(name, "cannot be read:", err)
		return
	}
	ours := graph.Formula(m)
	atoms, err := formula.Parse(ours)
	if err != nil {
		fmt.Println(name, "has a formula that cannot be read:", err)
		return
	}
	mass, err := formula.Mass(atoms)
	if err != nil {
		fmt.Println(name, "cannot be weighed:", err)
		return
	}
	fmt.Printf("%-24s %-10s %-10s %d %8.3f\n", name, record, ours, graph.Rings(m), mass)
}

// endregion
