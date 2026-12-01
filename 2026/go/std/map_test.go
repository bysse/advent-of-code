package std

import "testing"

func TestTopSort(t *testing.T) {
	data := [][2]int{
		{1, 20},
		{2, 50},
		{3, 10},
		{4, 100},
	}

	result := IntTopN(data, 2)
	if len(result) != 2 {
		t.Fatalf("got %d, want %d", len(result), 2)
	}
	if result[0][0] != 4 {
		t.Fatalf("got %d, want %d", result[0][0], 4)
	}
	if result[1][0] != 2 {
		t.Fatalf("got %d, want %d", result[1][0], 2)
	}
}
