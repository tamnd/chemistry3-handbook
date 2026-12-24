// Two lists of water samples, joined by the number of the sample and then, wrongly, by the name of the place.
//
//	go run ./F5/cmd/12-join
package main

import (
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/ask"
)

func main() {
	chloride, places1, err1 := load("F5/data/12-chloride.csv")
	warmth, places2, err2 := load("F5/data/12-warmth.csv")
	if err1 != nil || err2 != nil {
		fmt.Println(err1, err2)
		return
	}
	fmt.Println("rows:", len(chloride), "and", len(warmth))
	fmt.Println("keys that stand twice:", ask.Twice(chloride), ask.Twice(warmth))
	pairs, only1, only2 := ask.Join(chloride, warmth)
	fmt.Println("pairs by the number of the sample:", len(pairs))
	fmt.Printf("only in the first list: %q\n", only1)
	fmt.Printf("only in the second list: %q\n", only2)
	n := 0
	for _, a := range places1 {
		for _, b := range places2 {
			if a == b {
				n++
			}
		}
	}
	fmt.Println("pairs by the name of the place:", n)
}

// load reads lines of the form number,place,value and leaves out the lines that begin with #.
func load(path string) (rows []ask.Row, places []string, err error) {
	text, err := os.ReadFile(path)
	if err != nil {
		return nil, nil, err
	}
	for i, line := range strings.Split(strings.TrimRight(string(text), "\n"), "\n") {
		if strings.HasPrefix(line, "#") || strings.HasPrefix(line, "sample,") {
			continue
		}
		parts := strings.Split(line, ",")
		if len(parts) != 3 {
			return nil, nil, fmt.Errorf("%s, line %d: found %d parts, expected sample,place,value", path, i+1, len(parts))
		}
		rows = append(rows, ask.Row{Key: parts[0], Value: parts[2]})
		places = append(places, parts[1])
	}
	return rows, places, nil
}
