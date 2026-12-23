// Read a table and say what is in it. The program stops at the first line that it does not understand.
//
//	go run ./F5/cmd/03-read F5/data/03-gap.csv
package main

import (
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

func main() {
	if len(os.Args) != 2 {
		fmt.Println("write the path of one file behind the name of the program")
		os.Exit(2)
	}
	// region read
	file, err := os.Open(os.Args[1])
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
	t, err := table.Read(file)
	if err != nil {
		fmt.Println("the table cannot be read:", err)
		os.Exit(1)
	}
	fmt.Println("lines above the names:", len(t.Head))
	for _, name := range t.Names {
		mean, gaps := table.Mean(t.Columns[name])
		fmt.Printf("%s: %d rows, %d gaps, mean %.4f\n",
			name, len(t.Columns[name]), gaps, mean)
	}
	// endregion
}
