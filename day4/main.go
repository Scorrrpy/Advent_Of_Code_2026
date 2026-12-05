package main

import (
	"fmt"
	"strings"

	"adventofcode2026/utils"
)

// fits reports whether repeating some p-instruction sequence can produce
// barcode: within each residue class mod p, all known colors must agree.
func fits(barcode string, p int) bool {
	for start := 0; start < p; start++ {
		var color byte = '?'
		for i := start; i < len(barcode); i += p {
			c := barcode[i]
			if c == '?' {
				continue
			}
			if color == '?' {
				color = c
			} else if color != c {
				return false
			}
		}
	}
	return true
}

func minInstructions(barcode string) int {
	for p := 1; p < len(barcode); p++ {
		if fits(barcode, p) {
			return p
		}
	}
	return max(len(barcode), 1)
}

func part1(lines []string) int {
	total := 0
	for _, line := range lines {
		total += minInstructions(line)
	}
	return total
}

func part2(lines []string) int {
	return minInstructions(strings.Join(lines, ""))
}

func main() {
	lines, err := utils.ReadLines("day4.txt")
	if err != nil {
		panic(err)
	}
	fmt.Println("Part 1:", part1(lines))
	fmt.Println("Part 2:", part2(lines))
}
