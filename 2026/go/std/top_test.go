package std

import "testing"

func TestTopSort(t *testing.T) {
	data := [][2]int{
		{1, 20},
		{2, 50},
		{3, 10},
		{4, 100},
	}

	top := IntTopN(data, 2)
	if len(top) != 2 {
		t.Fatalf("got %d, want %d", len(top), 2)
	}
	if top[0][0] != 4 {
		t.Fatalf("got %d, want %d", top[0][0], 4)
	}
	if top[1][0] != 2 {
		t.Fatalf("got %d, want %d", top[1][0], 2)
	}
}

func TestMapNSort(t *testing.T) {
	data := map[int]int{
		1: 20,
		2: 50,
		3: 10,
		4: 100,
	}

	top := IntMapTopN(data, 2)
	if len(top) != 2 {
		t.Fatalf("got %d, want %d", len(top), 2)
	}
	if top[0][0] != 4 {
		t.Fatalf("got %d, want %d", top[0][0], 4)
	}
	if top[1][0] != 2 {
		t.Fatalf("got %d, want %d", top[1][0], 2)
	}

	bottom := IntMapBottomN(data, 2)
	if len(bottom) != 2 {
		t.Fatalf("got %d, want %d", len(bottom), 2)
	}
	if bottom[0][0] != 3 {
		t.Fatalf("got %d, want %d", bottom[0][0], 3)
	}
	if bottom[1][0] != 1 {
		t.Fatalf("got %d, want %d", bottom[1][0], 1)
	}
}
