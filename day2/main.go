package main

import (
	"fmt"
	"os"
	"strings"
)

const colors = "roygbv"

func dist(pos int, c byte) int {
	return ((strings.IndexByte(colors, c)-pos-1)%6+6)%6 + 1
}

func part1(program string) int {
	pos, steps := 0, 0
	for i := 0; i < len(program); i++ {
		c := program[i]
		steps += dist(pos, c)
		pos = strings.IndexByte(colors, c)
	}
	return steps
}

func part2(program string) int {
	remaining := map[byte]int{}
	for i := 0; i < len(program); i++ {
		remaining[program[i]]++
	}
	pos, steps := 0, 0
	for range len(program) {
		var best byte
		bestDist := 0
		for j := 0; j < len(colors); j++ {
			c := colors[j]
			if remaining[c] > 0 && dist(pos, c) > bestDist {
				best, bestDist = c, dist(pos, c)
			}
		}
		steps += bestDist
		pos = strings.IndexByte(colors, best)
		remaining[best]--
	}
	return steps
}

func main() {
	data, err := os.ReadFile("day2.txt")
	if err != nil {
		panic(err)
	}
	program := strings.TrimSpace(string(data))

	fmt.Println("Part 1:", part1(program))
	fmt.Println("Part 2:", part2(program))
}
