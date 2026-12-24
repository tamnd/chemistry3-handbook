package transform

import (
	"bufio"
	"fmt"
	"io"
	"math"
	"strconv"
	"strings"
)

// Read takes the record of an interferometer: two numbers on each line, with a comma between them. The first is the path
// difference in micrometres, and the second is the reading. Lines that begin with # are for people, and one line with
// names may stand before the numbers. It gives the step between two readings in centimetres, and the readings.
func Read(file io.Reader) (stepCM float64, readings []float64, err error) {
	lines := bufio.NewScanner(file)
	first, last := 0.0, 0.0
	for place := 1; lines.Scan(); place++ {
		line := strings.TrimSpace(lines.Text())
		if line == "" || strings.HasPrefix(line, "#") || line == "path_um,reading" {
			continue
		}
		words := strings.Split(line, ",")
		if len(words) != 2 {
			return 0, nil, fmt.Errorf("line %d: found %d numbers in %q, and expected 2, the path difference and the reading", place, len(words), line)
		}
		numbers := []float64{}
		for i, word := range words {
			number, wrong := strconv.ParseFloat(strings.TrimSpace(word), 64)
			if wrong != nil || math.IsNaN(number) || math.IsInf(number, 0) {
				return 0, nil, fmt.Errorf("line %d, column %d: found %q, and expected a number", place, i+1, word)
			}
			numbers = append(numbers, number)
		}
		path := numbers[0]
		switch len(readings) {
		case 0:
			first = path
		case 1:
			stepCM = (path - first) * 1e-4
			if stepCM <= 0 {
				return 0, nil, fmt.Errorf("line %d: the path difference %g does not come after %g; is the file sorted?", place, path, last)
			}
		default:
			// The file has four decimals, so a place may be wrong by one in the last of them, and the step as well.
			if expected := first + float64(len(readings))*stepCM*1e4; math.Abs(path-expected) > 0.3*stepCM*1e4 {
				return 0, nil, fmt.Errorf("line %d: found the path difference %g, and expected %.4f, because all steps must be equal", place, path, expected)
			}
		}
		last = path
		readings = append(readings, numbers[1])
	}
	if err := lines.Err(); err != nil {
		return 0, nil, err
	}
	if len(readings) < 2 {
		return 0, nil, fmt.Errorf("the file has %d readings, and a spectrum needs at least 2", len(readings))
	}
	return (last - first) * 1e-4 / float64(len(readings)-1), readings, nil
}
