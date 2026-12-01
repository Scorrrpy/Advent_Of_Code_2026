package main

import (
	"fmt"
	"log"

	"adventofcode2026/utils"
)

func main() {
	nums, err := utils.ReadInts("day1/day1.txt")
	if err != nil {
		log.Fatal(err)
	}

	counts := make(map[int]int)
	for _, id := range nums {
		counts[id]++
	}

	part_1 := getPossibleIds(counts, 1)
	part_2 := getPossibleIds(counts, 2)

	result_1 := 1
	for _, id := range part_1 {
		result_1 *= id
	}

	result_2 := 1
	for _, id := range part_2 {
		result_2 *= id
	}

	fmt.Println(part_1, part_2)
	fmt.Printf("Part 1: %d\nPart 2: %d", result_1, result_2)
}

func getPossibleIds(counts map[int]int, part int) [3]int {
	var possible_ids [3]int

	if part == 1 {
		for k := 0; k < 3; k++ {
			bestID := 0
			bestCount := 0
			for id, c := range counts {
				if c > bestCount {
					bestID = id
					bestCount = c
				}
			}
			possible_ids[k] = bestID
			delete(counts, bestID)
		}
	} else {
		for k := 0; k < 3; k++ {
			bestID := 0
			bestCount := len(counts)
			for id, c := range counts {
				if c < bestCount {
					bestID = id
					bestCount = c
				}
			}
			possible_ids[k] = bestID
			delete(counts, bestID)
		}
	}

	return possible_ids
}
