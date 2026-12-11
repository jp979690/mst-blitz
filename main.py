#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz — total weight of an MST, or -1.

Reads one graph from /input/<id>.in, writes the answer to /output/<id>.out.
Kruskal with union-find (path compression, union by rank); exact integers.
Standard library only, deterministic, no network.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n, m = nums[0], nums[1]
    edges = []
    idx = 2
    for _ in range(m):
        u, v, w = nums[idx], nums[idx + 1], nums[idx + 2]
        idx += 3
        edges.append((w, u, v))
    if n == 1:
        return 0
    edges.sort()
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = 0
    for w, u, v in edges:
        if u == v:
            continue  # a self-loop can never join two components
        ru, rv = find(u), find(v)
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            used += 1
            if used == n - 1:
                break
    return total if used == n - 1 else -1


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "r", encoding="utf-8") as f:
        data = f.read()
    answer = solve(data)
    out_id = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_id + ".out"), "w", encoding="utf-8") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
