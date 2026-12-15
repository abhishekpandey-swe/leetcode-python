class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Both null
        if not p and not q:
            return True
        # Only one is null
        if not p or not q:
            return False
        # Values differ
        if p.val != q.val:
            return False
        
        # Recursively compare left and right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)