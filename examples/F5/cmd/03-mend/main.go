// Mend a raw file of the enzyme runs. The program reads the raw file and never writes into it. It prints a
// clean table, and in the head of the table stands all that was changed.
//
//	go run ./F5/cmd/03-mend ../data/F5/frere-raw/raw/vo201.csv > vo201-clean.csv
package main

import (
	"bufio"
	"fmt"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

func main() {
	if len(os.Args) != 2 {
		fmt.Println("write the path of one raw file behind the name of the program")
		os.Exit(2)
	}
	file, err := os.Open(os.Args[1])
	if err != nil {
		stop(err)
	}
	all := []string{}
	lines := bufio.NewScanner(file)
	for lines.Scan() {
		all = append(all, lines.Text())
	}
	if lines.Err() != nil {
		stop(lines.Err())
	}
	file.Close()

	clean, err := mend(filepath.Base(os.Args[1]), all)
	if err != nil {
		stop(err)
	}
	for _, line := range clean {
		fmt.Println(line)
	}
}

// stop says what went wrong, beside the output and not in it, and ends the program.
func stop(err error) {
	fmt.Fprintln(os.Stderr, "nothing was mended:", err)
	os.Exit(1)
}

// region point
// mendTime takes the second point out of a time such as 1.091.667. It says if it did so.
func mendTime(field string) (string, bool) {
	if strings.Count(field, ".") != 2 {
		return field, false
	}
	minutes, rest, _ := strings.Cut(field, ".")
	return minutes + "." + strings.ReplaceAll(rest, ".", ""), true
}

// endregion

// mend makes the lines of the clean table from the lines of the raw file.
func mend(name string, all []string) ([]string, error) {
	head := []string{"# made by 03-mend from " + name}
	rows := []string{}
	mended, left := 0, 0
	inTable := false
	for i, line := range all {
		fields := strings.Split(line, ";")
		if inTable && len(fields) < 2 {
			return nil, fmt.Errorf("line %d: found one field, and a time and a reading were expected", i+1)
		}
		// region line
		switch {
		case !inTable && fields[0] == "min":
			inTable = true
		case !inTable, fields[0] == "final":
			head = append(head, "# raw: "+line)
		case strings.Trim(line, "; ") == "":
			left++
		default:
			time, changed := mendTime(fields[0])
			if changed {
				mended++
			}
			rows = append(rows, time+";"+fields[1])
		}
		// endregion
	}
	names := "time_min;absorbance"
	steps, err := checkSteps(names, rows)
	if err != nil {
		return nil, err
	}
	head = append(head,
		"# renamed: min is now time_min, Sample 1 is now absorbance",
		fmt.Sprintf("# mended: the second point was taken out of the times, and there were %d of them", mended),
		fmt.Sprintf("# left out: lines without a number: %d", left),
		steps)
	return append(append(head, names), rows...), nil
}

// checkSteps reads the mended table again and compares each step of the time with half a second.
func checkSteps(names string, rows []string) (string, error) {
	t, err := table.Read(strings.NewReader(names + "\n" + strings.Join(rows, "\n") + "\n"))
	if err != nil {
		return "", fmt.Errorf("the mended table cannot be read: %v", err)
	}
	minutes, err := t.Column("time_min")
	if err != nil {
		return "", err
	}
	// region steps
	for i := 1; i < len(minutes); i++ {
		step := 60 * (minutes[i] - minutes[i-1])
		if step < 0.4999 || step > 0.5001 {
			return "", fmt.Errorf("row %d: the step is %.4f s, and 0.5 s was expected",
				i+1, step)
		}
	}
	return fmt.Sprintf("# checked: %d rows, and each step is 0.5 s", len(minutes)), nil
	// endregion
}
