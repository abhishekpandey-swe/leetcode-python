from collections import deque

class Vec:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __sub__(self, other):
        return Vec(self.x - other.x, self.y - other.y)
    def dot(self, other):
        return self.x * other.x + self.y * other.y
    def det(self, other):
        return self.x * other.y - self.y * other.x

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        total_cost = sum(cost)
        q = deque([Vec(0, 0)])
        sum_num = sum_cost = 0
        for x, c in zip(nums, cost):
            sum_num += x
            sum_cost += c
            p = Vec(-sum_num - k, 1)
            while len(q) > 1 and p.dot(q[0]) >= p.dot(q[1]):
                q.popleft()
            p = Vec(sum_cost, p.dot(q[0]) + sum_num * sum_cost + k * total_cost)
            while len(q) > 1 and (q[-1] - q[-2]).det(p - q[-1]) <= 0:
                q.pop()
            q.append(p)
        return q[-1].y