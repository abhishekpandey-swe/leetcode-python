class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)
        
        # Build button masks for n bulbs (bit i represents bulb i+1)
        mask_all = (1 << n) - 1
        mask_even = 0
        mask_odd = 0
        mask_3k1 = 0
        
        for i in range(n):
            if (i + 1) % 2 == 0:
                mask_even |= (1 << i)
            if (i + 1) % 2 == 1:
                mask_odd |= (1 << i)
            if (i + 1) % 3 == 1:
                mask_3k1 |= (1 << i)
        
        masks = [mask_all, mask_even, mask_odd, mask_3k1]
        
        # Initial state: all bulbs on
        init = (1 << n) - 1
        current = {init}
        
        for _ in range(presses):
            nxt = set()
            for state in current:
                for m in masks:
                    nxt.add(state ^ m)
            current = nxt
        
        return len(current)