class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def serialize(node):
            if not node:
                return [None]
            return [node.val] + serialize(node.left) + serialize(node.right)
        
        return serialize(p) == serialize(q)