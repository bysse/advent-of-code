package main

import (
	"iter"
	"strconv"
)

type Node struct {
	used bool
	n    [4]int
	ns   int
}

func (n *Node) Add(node int) {
	if n == nil {
		panic("nil node")
	}
	n.used = true
	if n.ns == 0 {
		n.n[0] = node
		n.ns = 1
	} else {
		for i := 0; i < n.ns; i++ {
			if n.n[i] == node {
				break
			}
		}

		if n.ns == 4 {
			panic("Node is full! " + strconv.Itoa(node))
		}

		n.n[n.ns] = node
		n.ns += 1
	}
}

func (n *Node) Remove(node int) {
	if n == nil {
		panic("nil node")
	}
	for i := 0; i < n.ns; i++ {
		if n.n[i] == node {
			if i < n.ns-1 {
				n.n[i] = n.n[n.ns-1]
			}
			n.ns--
			break
		}
	}
}

func (n *Node) Values() iter.Seq[int] {
	return func(yield func(int) bool) {
		for i := 0; i < n.ns && i < len(n.n); i++ {
			if !yield(n.n[i]) {
				return
			}
		}
	}
}

func (n *Node) Clear() {
	n.used = false
	n.ns = 0
}

func (n *Node) Used() bool {
	return n != nil && n.used
}

func UsedNodes(ns []Node) int {
	count := 0
	for _, n := range ns {
		if n.used {
			count++
		}
	}
	return count
}

func FirstUsed(ns []Node) int {
	for id, n := range ns {
		if n.used {
			return id
		}
	}
	return -1
}
