from typing import List
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        graph = defaultdict(list)
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = [False] * n
        chars = list(s)

        for i in range(n):
            if visited[i]:
                continue
            # 1. DFS to collect all indices in this component
            component = []
            stack = [i]
            visited[i] = True
            while stack:
                node = stack.pop()
                component.append(node)
                for nb in graph[node]:
                    if not visited[nb]:
                        visited[nb] = True
                        stack.append(nb)

            # 2. Sort characters in the component and write them back in index order
            component.sort()
            sorted_chars = sorted(chars[idx] for idx in component)
            for idx, ch in zip(component, sorted_chars):
                chars[idx] = ch

        return "".join(chars)