class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        st = [0] * 101
        for b in bulbs:
            st[b] ^= 1
        return [i for i in range(1, 101) if st[i]]