import heapq
import re

__all__ = ["read", "lines", "ints", "top_n", "map_top_n", "map_bottom_n"]

color_to_num = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def read(path):
    with open(path) as f:
        return f.read().rstrip("\n")


def lines(s):
    return s.split("\n")


def ints(s):
    return [int(m) for m in re.findall(r"\d+", s)]


def top_n(data, n):
    """(key, value) pairs with the n largest values, descending."""
    return heapq.nlargest(n, data, key=lambda kv: kv[1])


def map_top_n(data, n):
    return top_n(data.items(), n)


def map_bottom_n(data, n):
    return heapq.nsmallest(n, data.items(), key=lambda kv: kv[1])
