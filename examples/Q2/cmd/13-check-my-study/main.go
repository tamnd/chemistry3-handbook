// Command 13-check-my-study looks into the folder of a study: are the files the ones of
// the list, does it name a seed and a version, and does the table come out again?
//
//	go run ./Q2/cmd/13-check-my-study Q2/folder/testdata/good
//	go run ./Q2/cmd/13-check-my-study Q2/folder/testdata/broken
//	go run ./Q2/cmd/13-check-my-study list my-folder
//
// With the word list it prints the lines for the file sums.txt of a new folder. Without a
// folder raw it leaves the table out.
package main

import (
	"fmt"
	"io/fs"
	"maps"
	"os"
	"slices"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/folder"
)

func main() {
	if len(os.Args) == 3 && os.Args[1] == "list" {
		sums, err := folder.Sums(os.DirFS(os.Args[2]))
		stop(err)
		for _, name := range slices.Sorted(maps.Keys(sums)) {
			fmt.Printf("%s  %s\n", sums[name], name)
		}
		return
	}
	if len(os.Args) != 2 {
		stop(fmt.Errorf("wanted one folder, as in: Q2/folder/testdata/good"))
	}
	dir := os.DirFS(os.Args[1])
	holes := 0
	word, err := folder.Look(dir)
	stop(err)
	for _, name := range slices.Sorted(maps.Keys(word)) {
		fmt.Printf("%-16s %s\n", name, word[name])
		if word[name] != "ok" {
			holes++
		}
	}
	for _, need := range []string{"seed", "version"} {
		line, name := folder.Says(dir, need)
		if name == "" {
			line, name = "NOT FOUND", "no file"
			holes++
		}
		fmt.Printf("%-16s %s (%s)\n", need+"?", line, name)
	}
	if _, err := fs.Stat(dir, "raw"); err == nil {
		table, err := folder.Warm(dir)
		stop(err)
		old, _ := fs.ReadFile(dir, "table.txt")
		if table == string(old) {
			fmt.Println("table again?     the same")
		} else {
			fmt.Printf("table again?     ANOTHER ONE:\n%s", table)
			holes++
		}
	}
	fmt.Println(holes, "holes")
	if holes > 0 {
		os.Exit(1)
	}
}

func stop(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, "13-check-my-study:", err)
		os.Exit(2)
	}
}
