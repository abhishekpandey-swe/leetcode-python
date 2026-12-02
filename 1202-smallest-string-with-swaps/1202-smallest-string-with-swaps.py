from typing import List
from collections import defaultdict, deque

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        uf = UnionFind(n)

        # 1. Union all swappable indices
        for a, b in pairs:
            uf.union(a, b)

        # 2. Group characters by root
        groups = defaultdict(list)
        for i in range(n):
            groups[uf.find(i)].append(s[i])

        # 3. Sort each group
        for chars in groups.values():
            chars.sort()

        # 4. Rebuild string by popping smallest available char per index
        queues = {root: deque(chars) for root, chars in groups.items()}
        result = []
        for i in range(n):
            result.append(queues[uf.find(i)].popleft())

        return "".join(result)