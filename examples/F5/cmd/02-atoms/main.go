// The atoms on both sides of an equation, counted with the parser of Chapter 1.
//
//	go run ./F5/cmd/02-atoms
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/equation"
)

func main() {
	// region sides
	left := []equation.Part{{N: 1, Text: "C3H8"}, {N: 4, Text: "O2"}}
	right := []equation.Part{{N: 3, Text: "CO2"}, {N: 4, Text: "H2O"}}
	before, err := equation.Atoms(left)
	if err != nil {
		fmt.Println(err)
		return
	}
	after, err := equation.Atoms(right)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println("before", before)
	fmt.Println("after ", after)
	// endregion

	fmt.Println("the other equations of the chapter")
	for _, e := range [][][]equation.Part{
		{{{N: 1, Text: "Fe2O3"}, {N: 3, Text: "CO"}}, {{N: 2, Text: "Fe"}, {N: 3, Text: "CO2"}}},
		{{{N: 1, Text: "CH4"}, {N: 2, Text: "O2"}}, {{N: 1, Text: "CO2"}, {N: 2, Text: "H2O"}}},
		{{{N: 6, Text: "CO2"}, {N: 6, Text: "H2O"}}, {{N: 1, Text: "C6H12O6"}, {N: 6, Text: "O2"}}},
		{{{N: 1, Text: "C3H8"}, {N: 4, Text: "O2"}}, {{N: 3, Text: "CO2"}, {N: 4, Text: "H2O"}}},
		{{{N: 1, Text: "C3H8"}, {N: 5, Text: "O2"}}, {{N: 3, Text: "CO2"}, {N: 4, Text: "H2O"}}},
	} {
		before, err1 := equation.Atoms(e[0])
		after, err2 := equation.Atoms(e[1])
		fmt.Println(before, err1, after, err2, fmt.Sprint(before) == fmt.Sprint(after))
	}
}
