class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Difference array: mark illumination range of existing lights
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1
        
        ans = 0
        cover = 0
        dark_len = 0
        
        # Traverse prefix sum, count length of continuous unlit segments
        for i in range(n):
            cover += diff[i]
            if cover == 0:
                dark_len += 1
            else:
                ans += (dark_len + 2) // 3
                dark_len = 0
        
        # Handle unlit segment at the end
        ans += (dark_len + 2) // 3
        return ans