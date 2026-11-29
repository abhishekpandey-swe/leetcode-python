class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Step 1: Interweave original and copied nodes
        curr = head
        while curr:
            new_node = Node(curr.val, curr.next) # Create copy, point next to original's next
            curr.next = new_node                 # Insert copy after original
            curr = new_node.next                 # Move to the next original node

        # Step 2: Set random pointers for the copied nodes
        curr = head
        while curr:
            if curr.random:
                # The copy's random is the copy of the original's random target
                curr.next.random = curr.random.next
            curr = curr.next.next # Move to the next original node

        # Step 3: Unweave the two lists
        new_head = head.next
        curr = head
        while curr:
            copy = curr.next
            curr.next = copy.next # Restore original list's next pointer
            if copy.next:
                copy.next = copy.next.next # Set copied list's next pointer
            curr = curr.next # Advance to next original node

        return new_head