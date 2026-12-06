package main

import "testing"

func TestAddRemove(t *testing.T) {
	n := Node{}

	n.Add(5)
	n.Add(10)
	n.Add(15)

	if n.ns != 3 {
		t.Errorf("n.ns = %d; want %d", n.ns, 3)
	}

	n.Remove(5)
	if n.ns != 2 && n.n[0] != 15 && n.n[1] != 10 {
		t.Errorf("Bad move")
	}

	n.Remove(10)
	if n.ns != 1 && n.n[0] != 15 {
		t.Errorf("Bad move 2")
	}
}
