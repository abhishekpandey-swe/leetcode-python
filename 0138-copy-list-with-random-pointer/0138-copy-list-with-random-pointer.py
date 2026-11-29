class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Seed the map to handle None pointers automatically
        memo = {None: None}

        def clone(node):
            if node in memo:
                return memo[node]
            
            # Create a new node and store it in the map *before* recursion
            new_node = Node(node.val)
            memo[node] = new_node
            
            new_node.next = clone(node.next)
            new_node.random = clone(node.random)
            
            return new_node

        return clone(head)