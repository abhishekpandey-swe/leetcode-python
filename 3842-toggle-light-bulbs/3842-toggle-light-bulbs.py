class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        cnt = [0] * 101
        for b in bulbs:
            cnt[b] += 1
        return [i for i in range(1, 101) if cnt[i] % 2 == 1]