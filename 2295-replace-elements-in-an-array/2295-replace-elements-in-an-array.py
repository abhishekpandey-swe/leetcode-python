class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # Map value -> index
        index_map = {val: i for i, val in enumerate(nums)}
        
        for old, new in operations:
            pos = index_map[old]
            nums[pos] = new
            # Update map: add new, remove old
            index_map[new] = pos
            del index_map[old]
        
        return nums